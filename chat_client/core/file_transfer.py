"""
文件传输模块 - 支持加密文件传输
功能：
1. 文件加密上传
2. 文件下载解密
3. 断点续传
4. 传输进度显示
"""
import os
import base64
import hashlib
from typing import Optional, Callable, Dict, Any
from pathlib import Path

from PySide6.QtCore import QObject, Signal, QThread, QFile, QIODevice
from PySide6.QtWidgets import QFileDialog, QMessageBox, QFrame

from core.api_client import APIClient
from core.crypto import encrypt_file, decrypt_file

import logging
logger = logging.getLogger(__name__)

class FileMessageWidget(QFrame):
    download_requested = Signal(str)  # file_id
    open_requested = Signal(str)      # file_path
class FileTransferWorker(QObject):
    """文件传输工作线程"""
    progress = Signal(int)          # 进度百分比
    finished = Signal(bool, str, object)  # (success, message, file_info)
    error = Signal(str)             # 错误信息
    
    def __init__(self, token: str, operation: str, **kwargs):
        super().__init__()
        self.token = token
        self.operation = operation  # 'upload' 或 'download'
        self.kwargs = kwargs
        self._is_cancelled = False
    
    def cancel(self):
        """取消传输"""
        self._is_cancelled = True
    
    def run(self):
        """执行传输操作"""
        try:
            if self.operation == 'upload':
                self._do_upload()
            elif self.operation == 'download':
                self._do_download()
        except Exception as e:
            logger.exception(f"File transfer error: {e}")
            self.error.emit(str(e))

    def _do_upload(self):
        """执行上传（支持加密）"""
        file_path = self.kwargs.get('file_path')
        receiver_id = self.kwargs.get('receiver_id')
        receiver_type = self.kwargs.get('receiver_type', 'private')
        public_keys = self.kwargs.get('public_keys')

        if not os.path.exists(file_path):
            self.error.emit("文件不存在")
            return

        try:
            file_size = os.path.getsize(file_path)
            file_name = os.path.basename(file_path)

            if receiver_type == 'friend':
                receiver_type = 'private'

            # 计算文件哈希
            sha256_hash = hashlib.sha256()
            with open(file_path, 'rb') as f:
                for chunk in iter(lambda: f.read(4096), b""):
                    sha256_hash.update(chunk)
            file_hash = sha256_hash.hexdigest()
            self.progress.emit(10)

            # 读取文件数据
            with open(file_path, 'rb') as f:
                file_data = f.read()

            # 初始化加密相关变量
            is_encrypted = False
            encrypted_key = ''
            iv = ''
            encrypted_keys = {}  # 确保在任何分支都被定义
            file_data_b64 = None

            # 判断加密类型
            if receiver_type == 'group':
                if not (public_keys and isinstance(public_keys, dict) and len(public_keys) > 0):
                    self.error.emit("无法获取群成员公钥")
                    return
                try:
                    from core.crypto import encrypt_file_for_group
                    self.progress.emit(30)
                    encrypted_data_b64, encrypted_keys, iv = encrypt_file_for_group(file_data, public_keys)
                    file_data_b64 = encrypted_data_b64
                    is_encrypted = True
                except Exception as e:
                    self.error.emit(f"群聊文件加密失败: {str(e)}")
                    return
            elif public_keys:
                if isinstance(public_keys, dict):
                    if len(public_keys) != 1:
                        self.error.emit("私聊公钥参数错误")
                        return
                    public_key = next(iter(public_keys.values()))
                else:
                    public_key = public_keys
                if not isinstance(public_key, str) or not public_key.strip():
                    self.error.emit("私聊公钥参数错误")
                    return
                try:
                    from core.crypto import encrypt_file
                    encrypted_data_b64, encrypted_key, iv = encrypt_file(file_data, public_key)
                    file_data_b64 = encrypted_data_b64
                    is_encrypted = True
                except Exception as e:
                    self.error.emit(f"文件加密失败: {str(e)}")
                    return
            else:
                # 不加密
                file_data_b64 = base64.b64encode(file_data).decode('utf-8')
                is_encrypted = False
                # encrypted_key 和 iv 保持为空字符串

            self.progress.emit(50)

            try:
                payload_size = len(base64.b64decode(file_data_b64))
            except Exception:
                self.error.emit("文件数据编码失败")
                return

            # 调用 API 上传
            from core.api_client import APIClient
            api_client = APIClient(token=self.token)
            api_client.set_refresh_token(self.kwargs.get('refresh_token'))
            response = api_client.upload_file(
                file_name=file_name,
                file_size=payload_size,
                file_hash=file_hash,
                file_data=file_data_b64,
                receiver_id=receiver_id,
                receiver_type=receiver_type,
                is_encrypted=is_encrypted,
                encrypted_key=encrypted_key,
                iv=iv,
                encrypted_keys=encrypted_keys
            )

            self.progress.emit(100)

            if response.get('success'):
                raw_data = response.get('data')
                if raw_data is None:
                    # 如果 data 不存在，尝试从顶层提取字段
                    file_info = {}
                    possible_fields = ['file_id', 'file_name', 'file_size', 'file_url', 'is_encrypted',
                                       'encrypted_keys', 'iv', 'timestamp']
                    for field in possible_fields:
                        if field in response:
                            file_info[field] = response[field]
                    if not file_info:
                        # 如果什么都没提取到，至少用上传时生成的 file_id 占位
                        file_info = {'file_id': file_id}
                elif isinstance(raw_data, dict):
                    file_info = raw_data
                else:
                    # raw_data 是其他类型（如字符串），包装成字典
                    file_info = {'file_id': raw_data}
                self.finished.emit(True, "上传成功", file_info)
            else:
                self.finished.emit(False, response.get('message', '上传失败'), {})

        except Exception as e:
            import logging
            logging.exception(f"Upload error: {e}")
            self.error.emit(f"上传失败: {str(e)}")

    def _do_download(self):
        file_id = self.kwargs.get('file_id')
        save_path = self.kwargs.get('save_path')
        private_key = self.kwargs.get('private_key')
        user_id = self.kwargs.get('user_id')  # 需要传递当前用户ID

        try:
            # 创建 API 客户端
            from core.api_client import APIClient
            api_client = APIClient(token=self.token)
            api_client.set_refresh_token(self.kwargs.get('refresh_token'))

            self.progress.emit(20)
            response = api_client.download_file(file_id)
            self.progress.emit(60)

            if not response.get('success'):
                self.finished.emit(False, response.get('message', '下载失败'), {})
                return

            data = response['data']
            file_data_b64 = data.get('file_data', '')
            is_encrypted = data.get('is_encrypted', False)
            encrypted_key = data.get('encrypted_key', '')
            iv = data.get('iv', '')
            encrypted_keys = data.get('encrypted_keys', {})  # 字典
            # 解码文件数据
            try:
                file_bytes = base64.b64decode(file_data_b64)
            except Exception as e:
                self.error.emit(f"文件数据解码失败: {str(e)}")
                return

            self.progress.emit(80)

            if is_encrypted and private_key:
                # 确定用哪个密钥解密
                if isinstance(encrypted_keys, dict):
                    key_for_me = None
                    if user_id is not None:
                        key_for_me = encrypted_keys.get(str(user_id))
                    if key_for_me:
                        encrypted_key = key_for_me

                if not encrypted_key:
                    self.error.emit("无法找到当前用户的加密密钥")
                    return

                from core.crypto import decrypt_file
                plain_bytes = decrypt_file(file_bytes, encrypted_key, iv, private_key)
            else:
                plain_bytes = file_bytes



            # 处理解密


            # 写入文件
            try:
                with open(save_path, 'wb') as f:
                    f.write(plain_bytes)
            except Exception as e:
                self.error.emit(f"保存文件失败: {str(e)}")
                return

            self.progress.emit(100)
            self.finished.emit(True, "下载成功", {'save_path': save_path})

        except Exception as e:
            import logging
            logging.exception(f"Download error: {e}")
            self.error.emit(f"下载失败: {str(e)}")


class FileTransferManager(QObject):
    upload_progress = Signal(str, int)                # file_id, progress
    upload_finished = Signal(str, bool, str, object)    # file_id, success, message, file_info
    download_progress = Signal(str, int)              # file_id, progress
    download_finished = Signal(str, bool, str, object)  # file_id, success, message, file_info
    
    def __init__(self, token: str, refresh_token: str = None):
        super().__init__()
        self.token = token
        self.refresh_token = refresh_token
        self._workers = {}
        self._threads = {}

    def upload_file(self, file_path: str, receiver_id: str, receiver_type: str = 'private',
                    public_keys: dict = None) -> str:
        """
        上传文件
        :param public_keys: 群聊时为 {user_id: public_key_pem} 字典；私聊时为 None 或单公钥（但为统一，可也用字典）
        """
        file_id = hashlib.md5(f"{file_path}{receiver_id}".encode()).hexdigest()
        worker = FileTransferWorker(
            token=self.token,
            operation='upload',
            file_path=file_path,
            receiver_id=receiver_id,
            receiver_type=receiver_type,
            public_keys=public_keys,
            refresh_token=self.refresh_token
        )
        # 连接信号
        worker.progress.connect(lambda p: self.upload_progress.emit(file_id, p))
        worker.finished.connect(lambda success, message, info: self.upload_finished.emit(file_id, success, message, info))
        worker.error.connect(lambda e: self.upload_finished.emit(file_id, False, e, {}))

        # 创建线程
        thread = QThread()
        worker.moveToThread(thread)
        thread.started.connect(worker.run)
        worker.finished.connect(thread.quit)
        worker.finished.connect(worker.deleteLater)
        thread.finished.connect(thread.deleteLater)

        self._workers[file_id] = worker
        self._threads[file_id] = thread
        thread.start()

        return file_id

    def download_file(self, file_id: str, save_path: str, private_key: str = None, user_id: str = None) -> str:
        """
        下载文件

        Args:
            file_id: 文件ID
            save_path: 保存路径
            private_key: 当前用户的私钥（用于解密加密文件）

        Returns:
            download_id: 下载任务ID
        """
        download_id = f"dl_{file_id}"

        # 创建工作线程，传递 private_key
        worker = FileTransferWorker(
            token=self.token,
            operation='download',
            file_id=file_id,
            save_path=save_path,
            private_key=private_key,
            user_id=user_id,
            refresh_token=self.refresh_token
        )

        # 连接信号
        worker.progress.connect(lambda p: self.download_progress.emit(file_id, p))
        worker.finished.connect(lambda success, message, info: self.download_finished.emit(download_id, success, message, info))
        worker.error.connect(lambda e: self.download_finished.emit(download_id, False, e, {}))

        # 创建线程
        thread = QThread()
        worker.moveToThread(thread)
        thread.started.connect(worker.run)
        worker.finished.connect(thread.quit)
        worker.finished.connect(worker.deleteLater)
        thread.finished.connect(thread.deleteLater)

        self._workers[download_id] = worker
        self._threads[download_id] = thread
        thread.start()

        return download_id
    
    def cancel_transfer(self, transfer_id: str):
        """取消传输"""
        if transfer_id in self._workers:
            self._workers[transfer_id].cancel()


class FilePicker:
    """文件选择器"""
    
    # 文件类型过滤器
    FILE_TYPES = {
        'image': '图片文件 (*.png *.jpg *.jpeg *.gif *.bmp *.webp)',
        'document': '文档文件 (*.pdf *.doc *.docx *.txt *.md)',
        'audio': '音频文件 (*.mp3 *.wav *.flac *.aac *.ogg)',
        'video': '视频文件 (*.mp4 *.avi *.mkv *.mov *.wmv)',
        'all': '所有文件 (*)',
        'custom': {
            'images': '图片文件 (*.png *.jpg *.jpeg *.gif *.bmp)',
            'documents': '文档 (*.pdf *.doc *.docx *.txt *.md *.xls *.xlsx)',
            'archives': '压缩文件 (*.zip *.rar *.7z *.tar *.gz)'
        }
    }
    
    @staticmethod
    def pick_file(parent=None, title: str = "选择文件", file_filter: str = None) -> Optional[str]:
        """
        选择单个文件
        
        Args:
            parent: 父窗口
            title: 对话框标题
            file_filter: 文件过滤器
            
        Returns:
            选择的文件路径，如果取消则返回 None
        """
        if file_filter is None:
            file_filter = FilePicker.FILE_TYPES['all']
        
        file_path, _ = QFileDialog.getOpenFileName(
            parent,
            title,
            "",
            file_filter
        )
        
        return file_path if file_path else None

    @staticmethod
    def pick_image(parent=None, title: str = "选择图片"):
        """
        选择图片文件
        :param parent: 父窗口
        :param title: 对话框标题
        :return: 选择的图片路径，如果取消则返回 None
        """
        return FilePicker.pick_file(parent, title, FilePicker.FILE_TYPES['image'])
    
    @staticmethod
    def pick_files(parent=None, title: str = "选择多个文件", file_filter: str = None) -> list:
        """
        选择多个文件
        
        Args:
            parent: 父窗口
            title: 对话框标题
            file_filter: 文件过滤器
            
        Returns:
            文件路径列表
        """
        if file_filter is None:
            file_filter = FilePicker.FILE_TYPES['all']
        
        file_paths, _ = QFileDialog.getOpenFileNames(
            parent,
            title,
            "",
            file_filter
        )
        
        return file_paths
    
    @staticmethod
    def pick_directory(parent=None, title: str = "选择文件夹") -> Optional[str]:
        """
        选择文件夹
        
        Args:
            parent: 父窗口
            title: 对话框标题
            
        Returns:
            选择的文件夹路径
        """
        dir_path = QFileDialog.getExistingDirectory(
            parent,
            title,
            ""
        )
        
        return dir_path if dir_path else None
    
    @staticmethod
    def save_file(parent=None, title: str = "保存文件", default_name: str = "", 
                  file_filter: str = None) -> Optional[str]:
        """
        保存文件对话框
        
        Args:
            parent: 父窗口
            title: 对话框标题
            default_name: 默认文件名
            file_filter: 文件过滤器
            
        Returns:
            保存的文件路径
        """
        if file_filter is None:
            file_filter = FilePicker.FILE_TYPES['all']
        
        file_path, _ = QFileDialog.getSaveFileName(
            parent,
            title,
            default_name,
            file_filter
        )
        
        return file_path if file_path else None


    @staticmethod
    def get_file_icon(file_name: str) -> str:
        """
        根据文件名获取对应的 Emoji 图标

        Args:
            file_name: 文件名

        Returns:
            Emoji 图标
        """
        ext = Path(file_name).suffix.lower()

        icon_map = {
            # 图片
            '.png': '🖼️', '.jpg': '🖼️', '.jpeg': '🖼️', '.gif': '🖼️',
            '.bmp': '🖼️', '.webp': '🖼️', '.svg': '🎨',
            # 文档
            '.pdf': '📕', '.doc': '📘', '.docx': '📘', '.txt': '📄',
            '.md': '📝', '.rtf': '📄',
            # 表格
            '.xls': '📊', '.xlsx': '📊', '.csv': '📊',
            # 演示
            '.ppt': '📊', '.pptx': '📊',
            # 音频
            '.mp3': '🎵', '.wav': '🎵', '.flac': '🎵', '.aac': '🎵',
            '.ogg': '🎵', '.m4a': '🎵', '.wma': '🎵',
            # 视频
            '.mp4': '🎬', '.avi': '🎬', '.mkv': '🎬', '.mov': '🎬',
            '.wmv': '🎬', '.flv': '🎬', '.webm': '🎬',
            # 压缩
            '.zip': '📦', '.rar': '📦', '.7z': '📦', '.tar': '📦',
            '.gz': '📦', '.bz2': '📦',
            # 代码
            '.py': '🐍', '.js': '📜', '.html': '🌐', '.css': '🎨',
            '.java': '☕', '.cpp': '⚙️', '.c': '⚙️', '.h': '⚙️',
            # 可执行
            '.exe': '⚙️', '.msi': '⚙️', '.apk': '📱', '.ipa': '📱',
        }

        return icon_map.get(ext, '📎')
    
    @staticmethod
    def format_file_size(size_bytes: int) -> str:
        """
        格式化文件大小
        
        Args:
            size_bytes: 文件大小（字节）
            
        Returns:
            格式化后的字符串
        """
        if size_bytes < 1024:
            return f"{size_bytes} B"
        elif size_bytes < 1024 * 1024:
            return f"{size_bytes / 1024:.1f} KB"
        elif size_bytes < 1024 * 1024 * 1024:
            return f"{size_bytes / (1024 * 1024):.1f} MB"
        else:
            return f"{size_bytes / (1024 * 1024 * 1024):.2f} GB"
    
    @staticmethod
    def get_file_info(file_path: str) -> Dict[str, Any]:
        """
        获取文件信息
        
        Args:
            file_path: 文件路径
            
        Returns:
            文件信息字典
        """
        if not os.path.exists(file_path):
            return {}
        
        stat = os.stat(file_path)
        
        return {
            'name': os.path.basename(file_path),
            'path': file_path,
            'size': stat.st_size,
            'size_formatted': FilePicker.format_file_size(stat.st_size),
            'extension': Path(file_path).suffix.lower(),
            'modified': stat.st_mtime,
            'icon': FilePicker.get_file_icon(file_path)
        }


class FileTransferError(Exception):
    """文件传输异常"""
    pass


# API Client 扩展方法（需要添加到 api_client.py）

