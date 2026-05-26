import sys
import uuid
import os
import platform

import logging

from PySide6.QtWidgets import *
from PySide6.QtCore import *
from PySide6.QtGui import *
from core.api_client import APIClient
from core.cache import Cache
from core.ws_client import WebSocketClient
from core.file_transfer import FileTransferManager, FilePicker
from ui.widgets.friend_item import FriendListItemWidget
from ui.widgets.group_item import GroupListItemWidget
from ui.widgets.request_item import PendingRequestItemWidget
from ui.widgets.emoji_picker import EmojiButtonWidget
from ui.widgets.file_message_item import FileMessageWidget

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout),  # 输出到控制台
        logging.FileHandler('chat_client.log', encoding='utf-8')  # 同时写入文件
    ]
)
logger = logging.getLogger(__name__)
class PreloadGroupKeysWorker(QObject):
    finished = Signal(list)  # list of missing user_ids
    
    def __init__(self, token, group_id):
        super().__init__()
        self.token = token
        self.group_id = group_id
        
    def run(self):
        try:
            from core.api_client import APIClient
            api = APIClient(self.token)
            result = api.group_detail(self.group_id)
            missing = []
            if result.get('success'):
                members = result['data']['members']
                for member in members:
                    missing.append(str(member['user_id']))
            self.finished.emit(missing)
        except Exception as e:
            print(f"PreloadGroupKeysWorker error: {e}")
            self.finished.emit([])

class GetPublicKeyWorker(QObject):
    finished = Signal(str, str)  # user_id, public_key (公钥字符串，失败为空)
    error = Signal(str, str)     # user_id, error_msg

    def __init__(self, token, user_id):
        super().__init__()
        self.token = token
        self.user_id = user_id

    def run(self):
        from core.api_client import APIClient
        api = APIClient(self.token)
        try:
            result = api.get_public_key(self.user_id)
            if result.get('success'):
                public_key = result['data'].get('public_key') if isinstance(result.get('data'), dict) else ''
                self.finished.emit(self.user_id, public_key or '')
            else:
                self.error.emit(self.user_id, result.get('message', '获取失败'))
        except Exception as e:
            import traceback
            traceback.print_exc()
            self.error.emit(self.user_id, f"异常: {str(e)}")

def load_group_members_public_keys(self, group_id):
    """加载群所有成员的公钥（异步）"""
    # 获取群详情（包含成员列表）
    result = self.api.group_detail(group_id)
    if result.get('success'):
        members = result['data']['members']
        # 为每个成员获取公钥（可能需要请求API）
        # 这里简化：如果成员是好友，可能已有缓存；否则需要请求
        # 实现一个函数 get_user_public_key_sync 或异步批量获取
        pass

# LoadFriendsWorker
class LoadFriendsWorker(QObject):
    finished = Signal(list)
    def __init__(self, token, refresh_token=None):
        super().__init__()
        self.token = token
        self.refresh_token = refresh_token
    def run(self):
        from core.api_client import APIClient
        api = APIClient(self.token)
        api.set_refresh_token(self.refresh_token)
        result = api.friend_list()
        if result.get('success'):
            self.finished.emit(result['data'])
        else:
            self.finished.emit([])

# LoadGroupsWorker
class LoadGroupsWorker(QObject):
    finished = Signal(list)
    def __init__(self, token, refresh_token=None):
        super().__init__()
        self.token = token
        self.refresh_token = refresh_token
    def run(self):
        from core.api_client import APIClient
        api = APIClient(self.token)
        api.set_refresh_token(self.refresh_token)
        result = api.my_groups()
        if result.get('success'):
            self.finished.emit(result['data'])
        else:
            self.finished.emit([])

# GroupMessageWorker
class GroupMessageWorker(QObject):
    finished = Signal(object)
    error = Signal(str)
    def __init__(self, token, group_id, text, sender_id, refresh_token=None, public_keys_cache=None):
        super().__init__()
        self.token = token
        self.group_id = group_id
        self.text = text
        self.sender_id = sender_id
        self.refresh_token = refresh_token
        self.public_keys_cache = public_keys_cache or {}
    def run(self):
        from core.api_client import APIClient
        api = APIClient(self.token)
        api.set_refresh_token(self.refresh_token)
        # 1. 获取群成员列表
        result = api.group_detail(self.group_id)
        if not result.get('success'):
            self.error.emit("获取群信息失败")
            return
        members = result['data']['members']
        # 2. 为每个成员获取公钥
        public_keys = {}
        for member in members:
            user_id = str(member['user_id'])
            
            # 先从缓存中查找
            if user_id in self.public_keys_cache:
                public_keys[user_id] = self.public_keys_cache[user_id]
                continue
                
            pub_result = api.get_public_key(user_id)
            if not pub_result.get('success'):
                self.error.emit(pub_result.get('message') or '无法获取群成员公钥')
                return
            public_key = None
            data = pub_result.get('data')
            if isinstance(data, dict):
                public_key = data.get('public_key')
            if not public_key:
                public_key = pub_result.get('public_key')
            if not public_key:
                self.error.emit('群成员公钥为空，无法进行群聊加密')
                return
            public_keys[user_id] = public_key
        # 3. 加密消息
        from core.crypto import encrypt_group_message
        encrypted_content, encrypted_keys, iv = encrypt_group_message(self.text, public_keys)
        # 4. 准备发送数据
        import uuid
        msg_data = {
            'type': 'group_message',
            'group_id': str(self.group_id),
            'content': encrypted_content,
            'encrypted_keys': encrypted_keys,
            'iv': iv,
            'client_msg_id': str(uuid.uuid4())
        }
        msg_data['plain_text'] = self.text
        self.finished.emit(msg_data)

# LoadMessagesWorker
class LoadMessagesWorker(QObject):
    finished = Signal(list, str, str)
    def __init__(self, token, user_id, target_id, target_type, refresh_token=None, before=None, limit=50):
        super().__init__()
        self.token = token
        self.user_id = user_id
        self.target_id = target_id
        self.target_type = target_type
        self.refresh_token = refresh_token
        self.before = before
        self.limit = limit
    def run(self):
        from core.api_client import APIClient
        api = APIClient(self.token)
        api.set_refresh_token(self.refresh_token)
        api.user_id = self.user_id  # 用于私聊消息查询
        try:
            if self.target_type == 'friend':
                result = api.get_private_messages(self.target_id, self.before, self.limit)
            elif self.target_type == 'group':
                result = api.get_group_messages(self.target_id, self.before, self.limit)
            else:
                result = {'success': False, 'data': []}
            if result.get('success'):
                messages = result['data']
            else:
                messages = []
        except Exception as e:
            messages = []
        self.finished.emit(messages, self.target_id, self.target_type)

# LoadRequestsWorker
class LoadRequestsWorker(QObject):
    finished = Signal(list)
    def __init__(self, token, refresh_token=None):
        super().__init__()
        self.token = token
        self.refresh_token = refresh_token
    def run(self):
        from core.api_client import APIClient
        api = APIClient(self.token)
        api.set_refresh_token(self.refresh_token)
        result = api.pending_requests()
        if result.get('success'):
            self.finished.emit(result['data'])
        else:
            self.finished.emit([])

# RespondRequestWorker
class RespondRequestWorker(QObject):
    finished = Signal(bool, str)
    def __init__(self, token, friendship_id, action, refresh_token=None):
        super().__init__()
        self.token = token
        self.friendship_id = friendship_id
        self.action = action
        self.refresh_token = refresh_token

    def run(self):
        try:
            from core.api_client import APIClient
            api = APIClient(self.token)
            api.set_refresh_token(self.refresh_token)
            result = api.respond_request(self.friendship_id, self.action)
            if result.get('success'):
                self.finished.emit(True, result.get('message', ''))
            else:
                self.finished.emit(False, result.get('message', '操作失败'))
        except Exception as e:
            print(f"RespondRequestWorker 异常: {e}")
            import traceback
            traceback.print_exc()
            self.finished.emit(False, f"异常: {str(e)}")

# LoadAISessionsWorker
class LoadAISessionsWorker(QObject):
    finished = Signal(list)
    def __init__(self, token, refresh_token=None):
        super().__init__()
        self.token = token
        self.refresh_token = refresh_token
    def run(self):
        from core.api_client import APIClient
        api = APIClient(self.token)
        api.set_refresh_token(self.refresh_token)
        result = api.list_ai_sessions()
        if result.get('success'):
            self.finished.emit(result['data'])
        else:
            self.finished.emit([])

# CreateAISessionWorker
class CreateAISessionWorker(QObject):
    finished = Signal(bool, object, str)
    def __init__(self, token, title, refresh_token=None):
        super().__init__()
        self.token = token
        self.title = title
        self.refresh_token = refresh_token
    def run(self):
        from core.api_client import APIClient
        api = APIClient(self.token)
        api.set_refresh_token(self.refresh_token)
        result = api.create_ai_session(self.title)
        if result.get('success'):
            self.finished.emit(True, result['data'], '')
        else:
            self.finished.emit(False, {}, result.get('message', '创建失败'))

# LoadAIMessagesWorker
class LoadAIMessagesWorker(QObject):
    finished = Signal(list)
    def __init__(self, token, session_id, refresh_token=None):
        super().__init__()
        self.token = token
        self.session_id = session_id
        self.refresh_token = refresh_token
    def run(self):
        from core.api_client import APIClient
        api = APIClient(self.token)
        api.set_refresh_token(self.refresh_token)
        result = api.get_ai_messages(self.session_id)
        if result.get('success'):
            self.finished.emit(result['data'])
        else:
            self.finished.emit([])








class MainWindow(QMainWindow):
    group_updated_signal = Signal(str)  # 传递 group_id
    def __init__(self, login_data, cache):

        try:
            print(f"MainWindow接收的login_data: {login_data}")
            super().__init__()
            print(f"MainWindow接收的login_data: {login_data}")  # 打印完整数据
            # 1. 先校验login_data是否为有效字典
            if not isinstance(login_data, dict):
                raise ValueError("登录数据必须是字典格式")
            # 2. 正确校验login_data中的access字段（外层）
            if 'access' not in login_data:
                raise KeyError("登录数据缺少access字段")
            # 3. 正确校验login_data中的user字段（外层）
            if 'user' not in login_data:
                raise KeyError("登录数据缺少user字段")
            self._loading_requests = False
            self._responding = False
            # 4. 保存Token和用户信息（正确读取）
            self.token = login_data['access']  # 从外层login_data读取access
            self.refresh_token = login_data.get('refresh', '')
            self.user_info = login_data['user']  # 读取user字典
            self.user_id = self.user_info['id']
            self.nickname = self.user_info['nickname']
            self.request_timer = QTimer()
            self.request_timer.timeout.connect(self.load_requests)
            self.request_timer.start(30000)  # 30秒刷新一次
            # 初始化当前聊天对象
            self.current_chat = None
            self.pending_public_key_friend_id = None

            # 5. 初始化UI+布局+WebSocket
            self.api = APIClient(self.token)
            self.api.set_refresh_token(self.refresh_token)
            self.api.user_id = self.user_id
            self.init_ui()
            self.ws_client = None
            self.ai_ws_client = None
            self.setup_websocket()
            self.load_friends()
            self.load_groups()
            self.load_requests()
            self.cache = cache
            self.public_keys_cache = self.cache.load_all_public_keys()
            self.private_key = self.cache.get_current_private_key()  # 获取私钥
            self.public_keys_cache = {}
            self.current_ai_response_chunks = []  # 用于累积 AI 流式响应
            self.load_ai_sessions()  # 调用加载 AI 会话
            
            # 初始化文件传输管理器
            self.file_transfer_manager = FileTransferManager(self.token, refresh_token=self.refresh_token)
            self.file_transfer_manager.upload_progress.connect(self.on_upload_progress)
            self.file_transfer_manager.upload_finished.connect(self.on_upload_finished)
            self.file_transfer_manager.download_progress.connect(self.on_download_progress)
            self.file_transfer_manager.download_finished.connect(self.on_download_finished)
            
            # 文件选择器
            self.file_picker = FilePicker()
            
            # 当前上传的文件
            self.current_uploads = {}  # file_id -> widget
        except Exception as e:
            print("=" * 50)
            print("MainWindow初始化失败！")
            import traceback
            traceback.print_exc()
            print("=" * 50)
            # 可以选择弹出一个错误提示框
            from PySide6.QtWidgets import QMessageBox
            QMessageBox.critical(None, "错误", f"主窗口初始化失败：{str(e)}")
            raise  # 重新抛出，让程序退出或上层处理

    def load_requests(self):
        """异步加载待处理好友请求"""
        if self._loading_requests:
            print("load_requests: 已有请求正在加载，跳过本次刷新")
            return

        self._loading_requests = True

        self.req_thread = QThread()
        self.req_worker = LoadRequestsWorker(self.token, self.refresh_token)
        self.req_worker.moveToThread(self.req_thread)
        self.req_thread.started.connect(self.req_worker.run)
        self.req_worker.finished.connect(self.on_requests_loaded)
        self.req_worker.finished.connect(self.req_thread.quit)
        self.req_worker.finished.connect(self.req_worker.deleteLater)
        self.req_thread.finished.connect(self.req_thread.deleteLater)
        self.req_thread.start()
    def init_ui(self):
        # 基础窗口属性
        self.setWindowTitle(f"聊天客户端 - {self.nickname}")
        self.setGeometry(100, 100, 1000, 700)  # 放大窗口，适配分栏
        self.setMinimumSize(800, 600)  # 设置最小窗口尺寸

        # ********** 核心修复：创建中心部件+水平布局，拼接左右面板 **********
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # 添加左侧面板（好友/群组列表）
        left_panel = self.create_left_panel()
        main_layout.addWidget(left_panel)

        # 添加右侧面板（聊天区域）
        right_panel = self.create_right_panel()
        main_layout.addWidget(right_panel, stretch=1)  # stretch=1 让聊天区域自适应拉伸

        # ********** 修复：添加状态栏（显示WebSocket连接状态）**********
        self.status_bar = self.statusBar()
        self.status_label = QLabel("⚫ 未连接")
        self.status_label.setStyleSheet("color: #999; padding: 2px 10px;")
        self.status_bar.addWidget(self.status_label)

    def create_left_panel(self):
        """创建左侧面板（好友/群组列表）"""
        panel = QWidget()
        panel.setFixedWidth(250)
        panel.setStyleSheet("background-color: #f5f5f5; border-right: 1px solid #ddd;")
        layout = QVBoxLayout(panel)
        layout.setContentsMargins(0, 0, 0, 0)
        # 顶部用户信息
        user_info_widget = QWidget()
        user_info_layout = QHBoxLayout(user_info_widget)
        user_info_layout.setContentsMargins(10, 10, 10, 10)
        avatar_label = QLabel()
        avatar_label.setFixedSize(40, 40)
        avatar_label.setStyleSheet("border-radius: 20px; background-color: #2196F3; color: white; font-size: 18px; qproperty-alignment: AlignCenter;")
        avatar_label.setText(self.user_info['nickname'][0].upper())
        user_info_layout.addWidget(avatar_label)
        name_label = QLabel(self.user_info['nickname'])
        name_label.setStyleSheet("font-weight: bold; font-size: 14px;")
        user_info_layout.addWidget(name_label)
        user_info_layout.addStretch()
        layout.addWidget(user_info_widget)
        # 搜索框
        search_input = QLineEdit()
        search_input.setPlaceholderText("搜索好友或群组...")
        search_input.setStyleSheet("margin: 5px 10px; padding: 5px; border: 1px solid #ccc; border-radius: 3px;")
        layout.addWidget(search_input)
        # 选项卡：好友 / 群组 / AI（后续可用 TabWidget）
        self.tab_widget = QTabWidget()
        self.tab_widget.addTab(self.create_friend_list(), "好友")
        self.tab_widget.addTab(self.create_group_list(), "群组")
        self.tab_widget.addTab(self.create_ai_list(), "AI助手")
        self.tab_widget.addTab(self.create_friend_requests_tab(), "好友请求")
        layout.addWidget(self.tab_widget)
        # 底部按钮区域
        btn_layout = QHBoxLayout()
        btn_layout.setContentsMargins(10, 10, 10, 10)
        add_friend_btn = QPushButton("➕ 添加好友")
        add_friend_btn.clicked.connect(self.on_add_friend)
        btn_layout.addWidget(add_friend_btn)
        create_group_btn = QPushButton("📢 创建群组")
        create_group_btn.clicked.connect(self.on_create_group)
        btn_layout.addWidget(create_group_btn)
        layout.addLayout(btn_layout)
        return panel

    def create_friend_requests_tab(self):
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 0)

        # 顶部工具栏
        toolbar = QHBoxLayout()
        refresh_btn = QPushButton("🔄 刷新")
        refresh_btn.clicked.connect(self.load_requests)
        toolbar.addWidget(refresh_btn)
        toolbar.addStretch()
        layout.addLayout(toolbar)

        self.requests_list = QListWidget()
        self.requests_list.setStyleSheet(
            "QListWidget { border: none; } QListWidget::item { padding: 8px; border-bottom: 1px solid #eee; }")
        layout.addWidget(self.requests_list)

        return widget

    def create_friend_list(self):
        """创建好友列表部件"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 0)
        self.friend_list = QListWidget()
        self.friend_list.setStyleSheet("QListWidget { border: none; } QListWidget::item { padding: 8px; border-bottom: 1px solid #eee; }")
        self.friend_list.itemClicked.connect(self.on_friend_selected)
        layout.addWidget(self.friend_list)
        return widget

    def create_group_list(self):
        """创建群组列表部件"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 0)
        self.group_list = QListWidget()
        self.group_list.setStyleSheet("QListWidget { border: none; } QListWidget::item { padding: 8px; border-bottom: 1px solid #eee; }")
        self.group_list.itemClicked.connect(self.on_group_selected)
        self.group_list.itemDoubleClicked.connect(self.on_group_double_clicked)
        layout.addWidget(self.group_list)
        return widget

    def on_group_double_clicked(self, item):
        group_data = item.data(Qt.UserRole)
        if not group_data:
            return
        # 打开群详情对话框（稍后实现）
        from ui.group_detail_dialog import GroupDetailDialog
        dialog = GroupDetailDialog(self.token, group_data, self)
        self.group_updated_signal.connect(dialog.on_group_updated_from_ws)
        dialog.exec()
    def create_ai_list(self):
        """创建AI会话列表部件"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(0, 0, 0, 0)
        self.ai_list = QListWidget()
        self.ai_list.setStyleSheet("QListWidget { border: none; } QListWidget::item { padding: 8px; border-bottom: 1px solid #eee; }")
        self.ai_list.itemClicked.connect(self.on_ai_session_selected)
        layout.addWidget(self.ai_list)
        # 新建会话按钮
        new_session_btn = QPushButton("➕ 新建对话")
        new_session_btn.clicked.connect(self.on_new_ai_session)
        layout.addWidget(new_session_btn)
        return widget

    def create_right_panel(self):
        """创建右侧聊天区域"""
        panel = QWidget()
        layout = QVBoxLayout(panel)
        layout.setContentsMargins(10, 10, 10, 10)
        # 聊天标题
        self.chat_title = QLabel("请选择一个聊天")
        self.chat_title.setStyleSheet("font-size: 16px; font-weight: bold; border-bottom: 1px solid #ddd; padding-bottom: 5px;")
        layout.addWidget(self.chat_title)
        # 消息显示区域
        self.message_display = QListWidget()
        self.message_display.setStyleSheet("""
            QListWidget {
                border: 1px solid #ddd;
                border-radius: 3px;
                background-color: #f5f5f5;
            }
            QListWidget::item {
                border: none;
                padding: 0px;
            }
        """)
        self.message_display.setVerticalScrollMode(QListWidget.ScrollPerPixel)
        self.message_display.setWordWrap(True)
        layout.addWidget(self.message_display, stretch=1)
        
        # 工具栏（在输入框上方）
        toolbar_layout = QHBoxLayout()
        toolbar_layout.setSpacing(8)
        
        # Emoji 按钮
        self.emoji_btn = EmojiButtonWidget()
        self.emoji_btn.emoji_selected.connect(self.insert_emoji)
        toolbar_layout.addWidget(self.emoji_btn)
        
        # 文件按钮
        self.file_btn = QPushButton("📎")
        self.file_btn.setFixedSize(36, 36)
        self.file_btn.setFont(QFont("Segoe UI Emoji", 14))
        self.file_btn.setCursor(QCursor(Qt.PointingHandCursor))
        self.file_btn.setStyleSheet("""
            QPushButton {
                border: none;
                border-radius: 18px;
                background-color: transparent;
            }
            QPushButton:hover {
                background-color: #e3f2fd;
            }
        """)
        self.file_btn.setToolTip("发送文件")
        self.file_btn.clicked.connect(self.on_file_button_clicked)
        toolbar_layout.addWidget(self.file_btn)
        
        # 图片按钮
        self.image_btn = QPushButton("🖼️")
        self.image_btn.setFixedSize(36, 36)
        self.image_btn.setFont(QFont("Segoe UI Emoji", 14))
        self.image_btn.setCursor(QCursor(Qt.PointingHandCursor))
        self.image_btn.setStyleSheet("""
            QPushButton {
                border: none;
                border-radius: 18px;
                background-color: transparent;
            }
            QPushButton:hover {
                background-color: #e3f2fd;
            }
        """)
        self.image_btn.setToolTip("发送图片")
        self.image_btn.clicked.connect(self.on_image_button_clicked)
        toolbar_layout.addWidget(self.image_btn)
        
        toolbar_layout.addStretch()
        layout.addLayout(toolbar_layout)
        
        # 输入区域
        input_layout = QHBoxLayout()
        self.message_input = QTextEdit()
        self.message_input.setMaximumHeight(80)
        self.message_input.setPlaceholderText("输入消息...")
        input_layout.addWidget(self.message_input, stretch=1)
        send_btn = QPushButton("发送")
        send_btn.setFixedSize(60, 60)
        send_btn.clicked.connect(self.on_send_message)
        input_layout.addWidget(send_btn)
        layout.addLayout(input_layout)
        return panel

    def setup_websocket(self):
        """初始化 WebSocket 连接"""
        # 普通聊天连接
        self.ws_client = WebSocketClient(self.token, path='/ws/chat/')
        self.ws_client.message_received.connect(self.on_websocket_message)
        self.ws_client.status_changed.connect(self.on_websocket_status)
        self.ws_client.connect_to_server()

        # AI 对话连接
        self.ai_ws_client = WebSocketClient(self.token, path='/ws/ai/')
        self.ai_ws_client.message_received.connect(self.on_websocket_message)
        self.ai_ws_client.status_changed.connect(self.on_websocket_status)
        self.ai_ws_client.connect_to_server()

    def load_groups(self):
        self.group_thread = QThread()
        self.group_worker = LoadGroupsWorker(self.token, self.refresh_token)
        self.group_worker.moveToThread(self.group_thread)
        self.group_thread.started.connect(self.group_worker.run)
        self.group_worker.finished.connect(self.on_groups_loaded)
        self.group_worker.finished.connect(self.group_thread.quit)
        self.group_worker.finished.connect(self.group_worker.deleteLater)
        self.group_thread.finished.connect(self.group_thread.deleteLater)
        self.group_thread.start()

    def load_friends(self):
        self.thread = QThread()
        self.worker = LoadFriendsWorker(self.token, self.refresh_token)
        self.worker.moveToThread(self.thread)
        self.thread.started.connect(self.worker.run)
        self.worker.finished.connect(self.on_friends_loaded)
        self.worker.finished.connect(self.thread.quit)
        self.worker.finished.connect(self.worker.deleteLater)
        self.thread.finished.connect(self.thread.deleteLater)
        self.thread.start()



    def load_ai_sessions(self):
        """异步加载 AI 会话列表"""
        self.ai_thread = QThread()
        self.ai_worker = LoadAISessionsWorker(self.token, self.refresh_token)
        self.ai_worker.moveToThread(self.ai_thread)
        self.ai_thread.started.connect(self.ai_worker.run)
        self.ai_worker.finished.connect(self.on_ai_sessions_loaded)
        self.ai_worker.finished.connect(self.ai_thread.quit)
        self.ai_worker.finished.connect(self.ai_worker.deleteLater)
        self.ai_thread.finished.connect(self.ai_thread.deleteLater)
        self.ai_thread.start()

    def on_ai_sessions_loaded(self, sessions):
        self.ai_list.clear()
        if not sessions:
            item = QListWidgetItem("暂无对话，点击「新建对话」开始")
            item.setTextAlignment(Qt.AlignCenter)
            self.ai_list.addItem(item)
            return

        for session in sessions:
            item = QListWidgetItem()
            widget = self.create_ai_session_item(session)
            item.setSizeHint(widget.sizeHint())
            item.setData(Qt.UserRole, session)
            self.ai_list.addItem(item)
            self.ai_list.setItemWidget(item, widget)
        self.friend_list.repaint()

    def create_ai_session_item(self, session):
        """创建 AI 会话列表项"""
        widget = QWidget()
        layout = QHBoxLayout(widget)
        layout.setContentsMargins(10, 8, 10, 8)

        avatar = QLabel()
        avatar.setFixedSize(36, 36)
        avatar.setStyleSheet(
            "border-radius: 18px; background-color: #9C27B0; color: white; font-size: 16px; qproperty-alignment: AlignCenter;")
        avatar.setText("AI")
        layout.addWidget(avatar)

        info_layout = QVBoxLayout()
        title_label = QLabel(session['title'])
        title_label.setStyleSheet("font-weight: bold;")
        time_label = QLabel(session['created_at'][:10])  # 只显示日期
        time_label.setStyleSheet("color: #666; font-size: 11px;")
        time_label.setFixedHeight(50)
        info_layout.addWidget(title_label)
        info_layout.addWidget(time_label)
        layout.addLayout(info_layout)

        layout.addStretch()
        return widget


    # ========== 事件处理 ==========
    def get_public_key(self, user_id):
        """从缓存获取公钥，若无返回None"""
        return self.public_keys_cache.get(user_id)

    def on_friend_selected(self, item):
        friend_data = item.data(Qt.UserRole)
        friend_id = friend_data['user_id']

        # 优先使用缓存
        cached_key = self.get_public_key(friend_id)
        if cached_key:
            self._start_chat_with_friend(friend_id, friend_data, cached_key)
            return

        # 防止重复请求同一个好友
        if self.pending_public_key_friend_id == friend_id:
            return

        # 显示加载状态
        self.chat_title.setText(f"正在获取 {friend_data['nickname']} 的公钥...")
        self.pending_public_key_friend_id = friend_id

        # 启动异步获取线程
        self.pkey_thread = QThread()
        self.pkey_worker = GetPublicKeyWorker(self.token, friend_id)
        self.pkey_worker.moveToThread(self.pkey_thread)
        self.pkey_thread.started.connect(self.pkey_worker.run)
        self.pkey_worker.finished.connect(self.on_public_key_got)
        self.pkey_worker.error.connect(self.on_public_key_error)
        self.pkey_worker.finished.connect(self.pkey_thread.quit)
        self.pkey_worker.finished.connect(self.pkey_worker.deleteLater)
        self.pkey_thread.finished.connect(self.pkey_thread.deleteLater)
        self.pkey_thread.start()

    def on_public_key_got(self, user_id, public_key):
        self.public_keys_cache[user_id] = public_key
        self.cache.save_public_key(user_id, public_key)
        # 仅当仍是当前等待的好友时才处理
        if self.pending_public_key_friend_id != user_id:
            return

        # 存入缓存
        self.public_keys_cache[user_id] = public_key

        # 从列表中获取好友数据
        friend_data = None
        for i in range(self.friend_list.count()):
            item = self.friend_list.item(i)
            data = item.data(Qt.UserRole)
            if data and str(data['user_id']) == str(user_id):
                friend_data = data
                break

        if friend_data:
            self._start_chat_with_friend(user_id, friend_data, public_key)
        else:
            # 理论上不会发生，但以防万一
            self.pending_public_key_friend_id = None
            self.chat_title.setText("请选择一个聊天")

    def on_public_key_error(self, user_id, error_msg):
        if self.pending_public_key_friend_id == user_id:
            self.pending_public_key_friend_id = None
            QMessageBox.warning(self, "获取公钥失败", f"无法获取该好友的公钥: {error_msg}")
            self.chat_title.setText("请选择一个聊天")

    def _start_chat_with_friend(self, friend_id, friend_data, public_key):
        """设置当前聊天对象并加载历史"""
        self.current_chat = {
            'type': 'friend',
            'id': friend_id,
            'name': friend_data['nickname'],
            'public_key': public_key
        }
        self.chat_title.setText(f"与 {friend_data['nickname']} 聊天中")
        self.load_chat_history(friend_id, 'friend')
        self.pending_public_key_friend_id = None

    def on_group_selected(self, item):
        group_data = item.data(Qt.UserRole)
        self.current_chat = {'type': 'group', 'id': group_data['id'], 'name': group_data['name']}
        self.chat_title.setText(f"群聊: {group_data['name']}")
        self.load_chat_history(group_data['id'], 'group')
        # 预加载群成员公钥
        self.preload_group_keys(group_data['id'])

    def preload_group_keys(self, group_id):
        self.preload_thread = QThread()
        self.preload_worker = PreloadGroupKeysWorker(self.token, group_id)
        self.preload_worker.moveToThread(self.preload_thread)
        self.preload_thread.started.connect(self.preload_worker.run)
        self.preload_worker.finished.connect(self.on_group_members_fetched_for_keys)
        self.preload_worker.finished.connect(self.preload_thread.quit)
        self.preload_worker.finished.connect(self.preload_worker.deleteLater)
        self.preload_thread.finished.connect(self.preload_thread.deleteLater)
        self.preload_thread.start()

    def on_group_members_fetched_for_keys(self, member_ids):
        for uid in member_ids:
            if uid != str(self.user_id) and not self.public_keys_cache.get(uid):
                self.fetch_public_key(uid)

    def on_ai_session_selected(self, item):
        """选中 AI 会话"""
        session_data = item.data(Qt.UserRole)
        self.current_chat = {'type': 'ai', 'id': session_data['id'], 'name': session_data['title']}
        self.chat_title.setText(f"AI: {session_data['title']}")
        self.load_ai_history(session_data['id'])

    def on_new_ai_session(self):
        """新建 AI 会话"""
        title, ok = QInputDialog.getText(self, "新建对话", "请输入对话标题（可选）")
        if not ok:
            return
        if not title.strip():
            title = "新对话"

        # 异步创建
        self.new_session_thread = QThread()
        self.new_session_worker = CreateAISessionWorker(self.token, title, self.refresh_token)
        self.new_session_worker.moveToThread(self.new_session_thread)
        self.new_session_thread.started.connect(self.new_session_worker.run)
        self.new_session_worker.finished.connect(self.on_ai_session_created)
        self.new_session_worker.finished.connect(self.new_session_thread.quit)
        self.new_session_worker.finished.connect(self.new_session_worker.deleteLater)
        self.new_session_thread.finished.connect(self.new_session_thread.deleteLater)
        self.new_session_thread.start()

    def on_ai_session_created(self, success, data, message):
        if success:
            self.load_ai_sessions()  # 刷新列表
            # 可选：自动选中新会话
        else:
            QMessageBox.warning(self, "创建失败", message)

    def load_ai_history(self, session_id):
        """加载 AI 会话的历史消息"""
        self.message_display.clear()

        # 加载提示
        loading_item = QListWidgetItem()
        loading_label = QLabel("加载中...")
        loading_label.setAlignment(Qt.AlignCenter)
        loading_label.setStyleSheet("color: #999; padding: 20px;")
        loading_item.setSizeHint(loading_label.sizeHint())
        self.message_display.addItem(loading_item)
        self.message_display.setItemWidget(loading_item, loading_label)

        self.ai_history_thread = QThread()
        self.ai_history_worker = LoadAIMessagesWorker(self.token, session_id, self.refresh_token)
        self.ai_history_worker.moveToThread(self.ai_history_thread)
        self.ai_history_thread.started.connect(self.ai_history_worker.run)
        self.ai_history_worker.finished.connect(self.on_ai_history_loaded)
        self.ai_history_worker.finished.connect(self.ai_history_thread.quit)
        self.ai_history_worker.finished.connect(self.ai_history_worker.deleteLater)
        self.ai_history_thread.finished.connect(self.ai_history_thread.deleteLater)
        self.ai_history_thread.start()

    def on_ai_history_loaded(self, messages):
        self.message_display.clear()
        if not messages:
            empty_item = QListWidgetItem()
            empty_label = QLabel("暂无消息，开始对话吧")
            empty_label.setAlignment(Qt.AlignCenter)
            empty_label.setStyleSheet("color: #999; padding: 20px;")
            empty_item.setSizeHint(empty_label.sizeHint())
            self.message_display.addItem(empty_item)
            self.message_display.setItemWidget(empty_item, empty_label)
            return
        for msg in messages:
            self.display_ai_message(msg)

    def display_ai_message(self, msg):
        """显示 AI 消息"""
        is_user = (msg['role'] == 'user')
        sender_name = "我" if is_user else "AI"
        time_str = msg.get('created_at', '')
        from core.utils import format_datetime
        time_display = format_datetime(time_str)

        from ui.widgets.text_message_item import TextMessageWidget
        widget = TextMessageWidget(
            content=msg['content'],
            sender_name=sender_name,
            timestamp=time_display,
            is_self=is_user
        )

        item = QListWidgetItem(self.message_display)
        item.setSizeHint(widget.sizeHint())
        self.message_display.setItemWidget(item, widget)
        self.message_display.scrollToBottom()

    def load_chat_history(self, target_id, target_type):
        """异步加载历史消息"""
        logger.info(f"开始加载历史消息: target_type={target_type}, target_id={target_id}")
        self.message_display.clear()


        # 创建加载提示条目
        loading_item = QListWidgetItem()
        loading_label = QLabel("加载中...")
        loading_label.setAlignment(Qt.AlignCenter)
        loading_label.setStyleSheet("color: #999; padding: 20px;")
        loading_item.setSizeHint(loading_label.sizeHint())
        self.message_display.addItem(loading_item)
        self.message_display.setItemWidget(loading_item, loading_label)

        # 创建并启动工作线程
        self.msg_thread = QThread()
        self.msg_worker = LoadMessagesWorker(
            self.token, self.user_id, target_id, target_type, self.refresh_token
        )
        self.msg_worker.moveToThread(self.msg_thread)
        self.msg_thread.started.connect(self.msg_worker.run)
        self.msg_worker.finished.connect(self.on_messages_loaded)
        self.msg_worker.finished.connect(self.msg_thread.quit)
        self.msg_worker.finished.connect(self.msg_worker.deleteLater)
        self.msg_thread.finished.connect(self.msg_thread.deleteLater)
        self.msg_thread.start()

    def on_messages_loaded(self, messages, target_id, target_type):
        """消息加载完成，显示消息"""
        logger.info(f"历史消息加载完成: target_id={target_id}, 消息数量={len(messages)}")
        if not messages:
            logger.warning("没有加载到任何历史消息")
        self.message_display.clear()
        if not messages:
            # 显示空状态提示
            empty_item = QListWidgetItem()
            empty_label = QLabel("暂无消息")
            empty_label.setAlignment(Qt.AlignCenter)
            empty_label.setStyleSheet("color: #999; padding: 20px;")
            empty_item.setSizeHint(empty_label.sizeHint())
            self.message_display.addItem(empty_item)
            self.message_display.setItemWidget(empty_item, empty_label)
            return

        try:
            my_id = str(self.user_info.get('id') or self.user_id)
        except Exception:
            my_id = str(self.user_id)

        if target_type == 'friend':
            from core.crypto import decrypt_message, decrypt_group_message
            for msg in messages:
                iv = msg.get('iv')
                if not iv:
                    continue
                encrypted_keys = msg.get('encrypted_keys')
                encrypted_key = msg.get('encrypted_key')
                try:
                    if isinstance(encrypted_keys, dict):
                        encrypted_key_for_me = encrypted_keys.get(my_id) or encrypted_keys.get(str(self.user_id))
                        if encrypted_key_for_me:
                            msg['content'] = decrypt_group_message(
                                msg.get('content', ''),
                                iv,
                                encrypted_key_for_me,
                                self.private_key
                            )
                            continue
                    if encrypted_key:
                        msg['content'] = decrypt_message(
                            msg.get('content', ''),
                            encrypted_key,
                            iv,
                            self.private_key
                        )
                    else:
                        msg['content'] = "[无法解密]"
                except Exception:
                    msg['content'] = "[解密失败]"
        elif target_type == 'group':
            from core.crypto import decrypt_group_message
            for msg in messages:
                encrypted_keys = msg.get('encrypted_keys')
                iv = msg.get('iv')
                if isinstance(encrypted_keys, dict) and iv:
                    try:
                        encrypted_key_for_me = encrypted_keys.get(my_id) or encrypted_keys.get(str(self.user_id))
                        if encrypted_key_for_me:
                            msg['content'] = decrypt_group_message(
                                msg.get('content', ''),
                                iv,
                                encrypted_key_for_me,
                                self.private_key
                            )
                        else:
                            msg['content'] = "[缺少本用户密钥材料]"
                    except Exception:
                        msg['content'] = "[解密失败]"
        for msg in messages:
            self.display_message(msg)

    def on_group_message_sent(self, msg_data):
        # 通过 WebSocket 发送
        self.ws_client.send_group_message(
            msg_data['group_id'],
            msg_data['content'],
            encrypted_keys=msg_data['encrypted_keys'],  # 注意参数名
            iv=msg_data['iv'],
            client_msg_id=msg_data['client_msg_id']
        )
        # 同时在自己的消息区域显示（回显）
        self.display_message({
            'sender_id': self.user_id,
            'content': msg_data.get('plain_text', ''),  # 显示明文
            'timestamp': QDateTime.currentDateTime().toString(Qt.ISODate)
        })

    def on_group_message_error(self, err_msg):
        QMessageBox.warning(self, "发送失败", f"群消息发送失败: {err_msg}")


    def on_send_message(self):
        """发送消息"""
        text = self.message_input.toPlainText().strip()
        if not text or not self.current_chat:
            return
        if self.current_chat['type'] == 'friend':
            try:
                from core.crypto import encrypt_private_message
                encrypted = encrypt_private_message(
                    text,
                    self.current_chat['public_key'],
                    self.private_key,
                    str(self.user_id),
                    str(self.current_chat['id'])
                )
            except Exception as e:
                QMessageBox.critical(self, "加密失败", f"消息加密失败: {str(e)}")
                return

                # 通过WebSocket发送
            self.ws_client.send_private_message(
                receiver_id=self.current_chat['id'],
                content=encrypted['content'],
                encrypted_key=encrypted['encrypted_key'],
                encrypted_keys=encrypted.get('encrypted_keys'),
                iv=encrypted['iv']
            )
            # 显示自己的消息（未加密显示）
            self.display_message({
                'sender_id': self.user_id,
                'content': text,  # 显示明文
                'timestamp': QDateTime.currentDateTime().toString(Qt.ISODate),
                'is_self': True
            })
        elif self.current_chat['type'] == 'group':
            self.group_msg_thread = QThread()
            self.group_msg_worker = GroupMessageWorker(
                self.token, self.current_chat['id'], text, self.user_id, self.refresh_token, self.public_keys_cache
            )
            self.group_msg_worker.moveToThread(self.group_msg_thread)
            self.group_msg_worker.finished.connect(self.on_group_message_sent)
            self.group_msg_worker.error.connect(self.on_group_message_error)
            self.group_msg_thread.started.connect(self.group_msg_worker.run)
            self.group_msg_worker.finished.connect(self.group_msg_thread.quit)
            self.group_msg_worker.finished.connect(self.group_msg_worker.deleteLater)
            self.group_msg_thread.finished.connect(self.group_msg_thread.deleteLater)
            self.group_msg_thread.start()
            self.message_input.clear()
        elif self.current_chat['type'] == 'ai':
            # AI 消息通过 WebSocket 发送（不加密）
            success = self.ai_ws_client.send_ai_message(self.current_chat['id'], text)
            if not success:
                QMessageBox.warning(self, "连接错误", "AI WebSocket未连接，请稍后再试")
                return

            # 显示用户消息
            self.display_ai_message({
                'role': 'user',
                'content': text,
                'created_at': QDateTime.currentDateTime().toString(Qt.ISODate)
            })
            # 准备接收 AI 响应
            self.current_ai_response_chunks = []
            
            # 添加正在思考状态的消息块
            from ui.widgets.text_message_item import TextMessageWidget
            self.current_ai_widget = TextMessageWidget(
                content="[AI正在思考...]",
                sender_name="AI",
                timestamp=QDateTime.currentDateTime().toString(Qt.ISODate),
                is_self=False
            )
            self.current_ai_item = QListWidgetItem(self.message_display)
            self.current_ai_item.setSizeHint(self.current_ai_widget.sizeHint())
            self.message_display.setItemWidget(self.current_ai_item, self.current_ai_widget)
            self.message_display.scrollToBottom()
            
        self.message_input.clear()

    def display_message(self, msg):
        """在消息区域显示一条消息（支持不同类型）"""
        logger.debug(f"显示消息: type={msg.get('message_type')}, sender={msg.get('sender_id')}")
        sender_id = msg.get('sender_id')
        if 'is_self' in msg:
            is_self = bool(msg.get('is_self'))
        else:
            try:
                my_id = str(self.user_info.get('id') or self.user_id)
            except Exception:
                my_id = str(self.user_id)
            is_self = (str(sender_id) == my_id)
        sender_name = "我" if is_self else msg.get('sender_nickname', '对方')
        time_str = msg.get('timestamp', '')
        from core.utils import format_datetime
        time_display = format_datetime(time_str)

        msg_type = msg.get('message_type', 'text')
        item = QListWidgetItem(self.message_display)

        if msg_type == 'file':
            # 文件消息
            from ui.widgets.file_message_item import FileMessageWidget
            file_id = msg.get('file_id') or msg.get('id')
            file_info = {
                'file_id': file_id,
                'file_name': msg.get('file_name', '未知文件'),
                'file_size': msg.get('file_size', 0),
                'is_encrypted': msg.get('is_encrypted', False),
                'file_url': msg.get('file_url', '')
            }
            widget = FileMessageWidget(file_info, is_sender=is_self)
            # 连接下载信号
            widget.download_requested.connect(self.download_file)
        else:
            # 文本消息（包括默认）
            from ui.widgets.text_message_item import TextMessageWidget
            widget = TextMessageWidget(
                content=msg['content'],
                sender_name=sender_name,
                timestamp=time_display,
                is_self=is_self
            )

        item.setSizeHint(widget.sizeHint())
        self.message_display.setItemWidget(item, widget)
        # 滚动到底部
        self.message_display.scrollToBottom()

    def preview_image(self, image_url):
        from PySide6.QtWidgets import QDialog, QVBoxLayout, QLabel
        from PySide6.QtGui import QPixmap
        from PySide6.QtCore import Qt
        import os
        # 假设 image_url 是本地路径或网络 URL，需要加载
        dialog = QDialog(self)
        dialog.setWindowTitle("图片预览")
        layout = QVBoxLayout(dialog)
        label = QLabel()
        pixmap = QPixmap(image_url)
        if not pixmap.isNull():
            # 缩放以适应屏幕
            screen = QApplication.primaryScreen().size()
            max_size = min(screen.width(), screen.height()) * 0.8
            pixmap = pixmap.scaled(max_size, max_size, Qt.KeepAspectRatio, Qt.SmoothTransformation)
            label.setPixmap(pixmap)
        else:
            label.setText("无法加载图片")
        layout.addWidget(label)
        dialog.exec()

    def on_websocket_message(self, data):
        logger.debug(f"收到 WebSocket 消息: {data.get('type')}")
        """处理 WebSocket 接收到的消息"""
        msg_type = data.get('type')
        if msg_type == 'private_message':
            msg = data['message']
            # 检查是否有加密字段
            if 'encrypted_key' in msg and 'iv' in msg:
                # 需要解密
                try:
                    from core.crypto import decrypt_message
                    decrypted_content = decrypt_message(
                        msg['content'],
                        msg['encrypted_key'],
                        msg['iv'],
                        self.private_key  # 注意：您需要在类中保存 private_key
                    )
                    msg['content'] = decrypted_content  # 替换为明文
                except Exception as e:
                    print(f"解密消息失败: {e}")
                    msg['content'] = "[解密失败]"
            # 如果当前聊天对象是发送者，则显示；否则可能提示新消息
            if self.current_chat and self.current_chat['type'] == 'friend' and self.current_chat['id'] == msg[
                'sender_id']:
                self.display_message(msg)
            else:
                # 可以更新好友列表中的未读计数
                pass
        elif msg_type == 'group_message':
            # 处理群消息（如果群消息也加密，需类似处理）
            msg = data['message']
            encrypted_keys = msg.get('encrypted_keys')
            iv = msg.get('iv')
            if isinstance(encrypted_keys, dict) and iv:
                try:
                    encrypted_key_for_me = encrypted_keys.get(str(self.user_info['id'])) or encrypted_keys.get(
                        str(self.user_id)
                    )
                    if encrypted_key_for_me:
                        from core.crypto import decrypt_group_message
                        msg['content'] = decrypt_group_message(
                            msg['content'],
                            iv,
                            encrypted_key_for_me,
                            self.private_key
                        )
                    else:
                        msg['content'] = "[缺少本用户密钥材料]"
                except Exception as e:
                    print(f"解密群消息失败: {e}")
                    msg['content'] = "[解密失败]"
            if self.current_chat and self.current_chat['type'] == 'group' and str(self.current_chat['id']) == str(msg.get('group_id', '')):
                self.display_message(msg)
        elif msg_type == 'ai_chunk':
            # 处理流式块（可实时显示或暂存）
            self.current_ai_response_chunks.append(data['content'])
            full_content = ''.join(self.current_ai_response_chunks)
            if hasattr(self, 'current_ai_widget') and self.current_ai_widget:
                self.current_ai_widget.update_content(full_content)
                self.current_ai_item.setSizeHint(self.current_ai_widget.sizeHint())
                self.message_display.scrollToBottom()
        elif msg_type == 'ai_complete':
            # AI 完整回复，保存并显示
            full_content = ''.join(self.current_ai_response_chunks)
            self.current_ai_response_chunks = []
            if hasattr(self, 'current_ai_widget') and self.current_ai_widget:
                self.current_ai_widget.update_content(full_content)
                self.current_ai_item.setSizeHint(self.current_ai_widget.sizeHint())
                self.message_display.scrollToBottom()
                self.current_ai_widget = None
                self.current_ai_item = None
            else:
                self.display_ai_message({
                    'role': 'assistant',
                    'content': full_content,
                    'created_at': data.get('timestamp', '')
                })
        elif msg_type == 'friend_status':
            # 更新好友在线状态
            self.update_friend_status(data['user_id'], data['is_online'])
        elif msg_type == 'friendship_update':
            QTimer.singleShot(0, self.load_requests)
            QTimer.singleShot(0, self.load_friends)
        elif msg_type in ('group_update', 'group_member_update'):
            logger.info(f"收到群组更新事件: {msg_type}, 动作: {data.get('action')}")
            QTimer.singleShot(0, self.load_groups)
            group_id_str = str(data.get('group_id', ''))
            if group_id_str:
                self.group_updated_signal.emit(group_id_str)
            # 如果当前聊天正是该群，可能还需要刷新消息等，这里主要刷新群列表和详情
        elif msg_type == 'error':
            QMessageBox.warning(self, "WebSocket 错误", data['message'])

    def on_websocket_status(self, status):
        """WebSocket 连接状态变化"""
        if status == 'connected':
            self.status_label.setText("🟢 已连接")
            self.status_label.setStyleSheet("color: #4CAF50; padding: 2px 10px;")
        else:
            self.status_label.setText("⚫ 未连接")
            self.status_label.setStyleSheet("color: #999; padding: 2px 10px;")

    # main_window.py - 找到update_friend_status方法，替换为以下代码
    def update_friend_status(self, user_id, is_online):
        """更新好友列表中的在线状态显示"""
        for i in range(self.friend_list.count()):
            item = self.friend_list.item(i)
            data = item.data(Qt.UserRole)
            if data and str(data['user_id']) == str(user_id):
                widget = self.friend_list.itemWidget(item)
                if widget:
                    # 通过对象名称精准找到状态标签
                    status_label = widget.findChild(QLabel, "friendStatusLabel")
                    if status_label:
                        color = "#4CAF50" if is_online else "#999999"
                        status_label.setStyleSheet(f"border-radius: 4px; background-color: {color};")
                    break
    # ========== 按钮回调 ==========
    # main_window.py - 找到on_add_friend方法，替换为以下代码
    def on_add_friend(self):
        try:
            from ui.dialogs.add_friend_dialog import AddFriendDialog
            # 关键修复：传入Token而非user_id，父窗口为self
            dialog = AddFriendDialog(token=self.token, parent=self)
            # 绑定信号：发送请求成功后刷新好友列表
            dialog.request_sent.connect(self.load_friends)
            if dialog.exec():
                self.load_friends()  # 双重保障：弹窗关闭后再刷新一次
        except ImportError as e:
            QMessageBox.critical(self, "错误", f"导入添加好友弹窗失败：{str(e)}")
        except Exception as e:
            QMessageBox.critical(self, "错误", f"打开添加好友弹窗失败：{str(e)}")

    def on_friends_loaded(self, friends):
        self.friends = friends
        self.friend_list.clear()
        if not friends:
            item = QListWidgetItem("暂无好友")
            item.setTextAlignment(Qt.AlignCenter)
            self.friend_list.addItem(item)
            return

        for friend in friends:
            item = QListWidgetItem()
            widget = FriendListItemWidget(friend)
            item.setSizeHint(widget.sizeHint())
            item.setData(Qt.UserRole, friend)  # 存储好友数据
            self.friend_list.addItem(item)
            self.friend_list.setItemWidget(item, widget)
        self.friend_list.repaint()
    def on_create_group(self):
        try:
            from ui.dialogs.create_group_dialog import CreateGroupDialog
            dialog = CreateGroupDialog(self.token, self)
            if dialog.exec():
                self.load_groups()
        except Exception as e:
            import traceback
            traceback.print_exc()  # 打印完整堆栈
            QMessageBox.critical(self, "错误", f"打开创建群组弹窗失败：{str(e)}")

    def get_group_member_public_keys(self, group_id: str, include_self: bool = False) -> dict:
        """
        获取群成员公钥字典（如果缺失则返回不完整的公钥字典，并异步获取缺失项）
        注意：调用 api.group_detail 是同步的，如果太慢可能会稍微卡顿。建议通过缓存成员列表优化。
        """
        result = self.api.group_detail(group_id)
        if not result.get('success'):
            logger.error(f"获取群详情失败: {result.get('message')}")
            return {}

        members = result['data']['members']
        public_keys = {}
        missing = []

        for member in members:
            user_id = str(member['user_id'])
            if not include_self and user_id == str(self.user_id):
                continue
            key = self.public_keys_cache.get(user_id)
            if key:
                public_keys[user_id] = key
            else:
                missing.append(user_id)

        # 异步获取缺失的公钥
        for uid in missing:
            self.fetch_public_key(uid)

        return public_keys
            
    



    def on_groups_loaded(self, groups):
        self.groups = groups
        self.group_list.clear()
        if not groups:
            item = QListWidgetItem("暂无群组")
            item.setTextAlignment(Qt.AlignCenter)
            self.group_list.addItem(item)
        else:
            for group in groups:
                item = QListWidgetItem()
                widget = GroupListItemWidget(group)
                item.setSizeHint(widget.sizeHint())
                item.setData(Qt.UserRole, group)
                self.group_list.addItem(item)
                self.group_list.setItemWidget(item, widget)
                
                # 如果当前正在聊天的群组信息更新了，同步更新标题
                if self.current_chat and self.current_chat.get('type') == 'group' and str(self.current_chat.get('id')) == str(group['id']):
                    self.current_chat['name'] = group['name']
                    self.chat_title.setText(f"群聊: {group['name']}")
                
        # 检查当前聊天的群组是否还在列表中，如果不在了，说明被踢出或者解散了
        if self.current_chat and self.current_chat.get('type') == 'group':
            group_still_exists = any(str(g['id']) == str(self.current_chat['id']) for g in groups)
            if not group_still_exists:
                # 提示被移出群组，并清空聊天界面
                self.chat_title.setText("未选择聊天")
                if hasattr(self, 'message_display'):
                    self.message_display.clear()
                self.current_chat = None
                if hasattr(self, 'message_input'):
                    self.message_input.clear()

        self.ai_list.repaint()

    def load_requests(self):
        """异步加载待处理好友请求"""
        if self._loading_requests:
            print("load_requests: 已有请求正在加载，跳过本次刷新")
            return

        self._loading_requests = True

        self.req_thread = QThread()
        self.req_worker = LoadRequestsWorker(self.token, self.refresh_token)
        self.req_worker.moveToThread(self.req_thread)
        self.req_thread.started.connect(self.req_worker.run)
        self.req_worker.finished.connect(self.on_requests_loaded)
        self.req_worker.finished.connect(self.req_thread.quit)
        self.req_worker.finished.connect(self.req_worker.deleteLater)
        self.req_thread.finished.connect(self.req_thread.deleteLater)
        self.req_thread.start()

    def on_requests_loaded(self, requests):
        try:
            print(">>> on_requests_loaded, count:", len(requests))
            self.requests_list.clear()
            if not requests:
                item = QListWidgetItem("暂无待处理请求")
                item.setTextAlignment(Qt.AlignCenter)
                self.requests_list.addItem(item)
                return

            for req in requests:
                print("    Creating widget for request")
                item = QListWidgetItem()
                widget = PendingRequestItemWidget(req)
                widget.accepted.connect(self.on_request_accepted)
                widget.rejected.connect(self.on_request_rejected)
                item.setSizeHint(widget.sizeHint())
                item.setData(Qt.UserRole, req)
                self.requests_list.addItem(item)
                self.requests_list.setItemWidget(item, widget)
        finally:
            # 无论成功或异常，都重置标志，以便下次可继续加载
            self._loading_requests = False

    def on_request_accepted(self, friendship_id, sender_id):
        """接受好友请求"""
        self.respond_to_request(friendship_id, 'accept')

    def on_request_rejected(self, friendship_id, sender_id):
        """拒绝好友请求"""
        self.respond_to_request(friendship_id, 'reject')

    def respond_to_request(self, friendship_id, action):
        """响应好友请求 - 修复崩溃问题"""
        if self._responding:
            print("已有请求正在处理，请稍候")
            return
        self._responding = True

        self.resp_thread = QThread()
        self.resp_worker = RespondRequestWorker(self.token, friendship_id, action, self.refresh_token)
        self.resp_worker.moveToThread(self.resp_thread)

        # 关键修复：使用 QueuedConnection 确保在主线程执行回调
        self.resp_thread.started.connect(self.resp_worker.run)
        self.resp_worker.finished.connect(
            lambda success, msg: self._on_request_finished_safe(success, msg, action),
            type=Qt.QueuedConnection  # 确保在主线程执行
        )
        self.resp_worker.finished.connect(self.resp_thread.quit)
        self.resp_worker.finished.connect(self.resp_worker.deleteLater)
        self.resp_thread.finished.connect(self.resp_thread.deleteLater)
        self.resp_thread.start()

    def _on_request_finished_safe(self, success, msg, action):
        """安全处理请求响应 - 在主线程执行"""
        self._responding = False
        
        try:
            if success:
                QMessageBox.information(self, "成功", f"已{'接受' if action == 'accept' else '拒绝'}好友请求")
                # 延迟刷新，避免阻塞
                QTimer.singleShot(300, self.load_requests)
                QTimer.singleShot(500, self.load_friends)
            else:
                QMessageBox.warning(self, "失败", msg)
        except Exception as e:
            print(f"处理请求响应时出错: {e}")
            import traceback
            traceback.print_exc()

    def on_request_responded(self, success, msg, action):
        """保留此方法以兼容旧代码"""
        self._on_request_finished_safe(success, msg, action)

    def closeEvent(self, event):
        """窗口关闭时清理资源"""
        # 停止定时器
        if hasattr(self, 'request_timer') and self.request_timer.isActive():
            self.request_timer.stop()

        # 停止 WebSocket
        if hasattr(self, 'ws_client'):
            self.ws_client.disconnect()
        if hasattr(self, 'ai_ws_client'):
            self.ai_ws_client.disconnect()

        threads = []
        thread_attrs = ['thread', 'group_thread', 'req_thread', 'msg_thread',
                        'pkey_thread', 'ai_thread', 'new_session_thread',
                        'ai_history_thread', 'group_msg_thread']

        for attr in thread_attrs:
            thread = getattr(self, attr, None)
            if thread is not None:
                try:
                    if thread.isRunning():
                        thread.quit()
                        threads.append(thread)
                except RuntimeError:
                    # 对象已删除，忽略
                    pass

        # 等待线程结束（最多等待3秒）
        for thread in threads:
            try:
                if not thread.wait(3000):
                    print(f"线程 {thread} 未能正常退出，强制终止")
                    thread.terminate()
            except RuntimeError:
                pass

        event.accept()

    def insert_emoji(self, emoji_char: str):
        """插入表情到输入框"""
        cursor = self.message_input.textCursor()
        cursor.insertText(emoji_char)
        self.message_input.setFocus()

    def on_file_button_clicked(self):
        """文件按钮点击"""
        if not self.current_chat:
            QMessageBox.warning(self, "提示", "请先选择一个聊天对象")
            return

        file_path = self.file_picker.pick_file(self)
        if not file_path:
            return

        self.send_file(file_path)

    def on_image_button_clicked(self):
        """图片按钮点击"""
        if not self.current_chat:
            QMessageBox.warning(self, "提示", "请先选择一个聊天对象")
            return

        file_path = self.file_picker.pick_image(self)
        if not file_path:
            return

        self.send_file(file_path)

    def send_file(self, file_path: str):
        logger.info(f"准备发送文件: {file_path}, 当前聊天类型={self.current_chat['type']}")
        """发送文件"""
        if not self.current_chat:
            QMessageBox.warning(self, "提示", "请先选择一个聊天对象")
            return

        target_id = self.current_chat.get('id')
        target_type = self.current_chat.get('type', 'friend')

        if not target_id:
            QMessageBox.warning(self, "错误", "无法获取聊天对象ID")
            return

        # 获取接收者公钥（用于加密）
        public_keys = None
        if target_type == 'group':
            # 获取群成员公钥
            public_keys = self.get_group_member_public_keys(target_id)
            if not public_keys:
                QMessageBox.warning(self, "提示", "无法获取群成员公钥，请稍后重试")
                return
        elif target_type == 'friend':
            # 私聊，获取好友公钥
            friend_pub = self.public_keys_cache.get(target_id)
            if not friend_pub:
                self.fetch_public_key(target_id)
                return
            public_keys = friend_pub
        # 获取文件信息
        file_name = os.path.basename(file_path)
        file_size = os.path.getsize(file_path)

        # 创建上传进度组件并插入到消息列表
        from ui.widgets.file_message_item import FileUploadWidget
        upload_widget = FileUploadWidget(file_name, file_size)

        # 创建列表项并设置widget
        item = QListWidgetItem()
        item.setSizeHint(upload_widget.sizeHint())
        self.message_display.addItem(item)
        self.message_display.setItemWidget(item, upload_widget)
        self.message_display.scrollToBottom()

        # 开始上传
        file_id = self.file_transfer_manager.upload_file(
            file_path, target_id, target_type, public_keys
        )

        if file_id:
            # 保存上传任务信息，以便完成后更新
            self.current_uploads[file_id] = {
                'item': item,
                'widget': upload_widget,
                'file_name': file_name,
                'file_size': file_size,
                'target_id': target_id,
                'target_type': target_type,
                'is_sender': True
            }
        else:
            # 上传启动失败，移除临时条目
            self.message_display.takeItem(self.message_display.row(item))
            QMessageBox.warning(self, "错误", "文件上传失败")

    def on_upload_progress(self, file_id: str, progress: int):
        """上传进度更新"""
        if file_id in self.current_uploads:
            upload_info = self.current_uploads[file_id]
            upload_info['widget'].set_progress(progress)

    def on_upload_finished(self, file_id: str, success: bool, message: str, file_info: dict):
        logger.info(f"文件上传完成: file_id={file_id}, success={success}, message={message}, file_info={file_info}")
        # 确保 file_info 是字典
        if not isinstance(file_info, dict):
            file_info = {'file_id': file_info}

        if file_id in self.current_uploads:
            upload_info = self.current_uploads.pop(file_id)
            item = upload_info['item']
            row = self.message_display.row(item)
            if row >= 0:
                self.message_display.takeItem(row)

            if success:
                file_data = {
                    'file_id': file_info.get('file_id', file_id),
                    'file_name': file_info.get('file_name', upload_info['file_name']),
                    'file_size': file_info.get('file_size', upload_info['file_size']),
                    'is_encrypted': file_info.get('is_encrypted', False),
                    'file_url': file_info.get('file_url', '')
                }
                file_data.update(file_info)  # 合并其他字段

                file_widget = FileMessageWidget(file_data, is_sender=True)
                file_widget.download_requested.connect(self.download_file)

                new_item = QListWidgetItem()
                new_item.setSizeHint(file_widget.sizeHint())
                if row >= 0:
                    self.message_display.insertItem(row, new_item)
                else:
                    self.message_display.addItem(new_item)
                self.message_display.setItemWidget(new_item, file_widget)
            else:
                from ui.widgets.text_message_item import TextMessageWidget
                error_widget = TextMessageWidget(
                    content=f"❌ 文件 {upload_info['file_name']} 上传失败",
                    sender_name="系统",
                    timestamp="",
                    is_self=False
                )
                new_item = QListWidgetItem()
                new_item.setSizeHint(error_widget.sizeHint())
                if row >= 0:
                    self.message_display.insertItem(row, new_item)
                else:
                    self.message_display.addItem(new_item)
                self.message_display.setItemWidget(new_item, error_widget)

            self.message_display.scrollToBottom()

    def on_download_progress(self, file_id: str, progress: int):
        """下载进度更新"""
        # 可以在状态栏显示下载进度
        self.statusBar().showMessage(f"下载中... {progress}%", 2000)

    def on_download_finished(self, file_id: str, success: bool, message: str, file_info: dict):
        """下载完成"""
        if success:
            save_path = file_info.get('save_path', '')
            self.statusBar().showMessage(f"文件已下载: {os.path.basename(save_path)}", 3000)
            # 打开文件夹
            if platform.system() == 'Windows':
                os.startfile(os.path.dirname(save_path))
            elif platform.system() == 'Darwin':
                os.system(f'open "{os.path.dirname(save_path)}"')
            else:
                os.system(f'xdg-open "{os.path.dirname(save_path)}"')
        else:
            QMessageBox.warning(self, "错误", f"文件下载失败: {message}")

    def download_file(self, file_id: str, file_name: str = ''):
        """下载文件"""
        # 获取文件信息（检查是否需要解密）
        result = self.api.get_file_info(file_id)
        if not result.get('success'):
            QMessageBox.warning(self, "错误", "获取文件信息失败")
            return

        file_info = result.get('data', {})
        is_encrypted = file_info.get('is_encrypted', False)
        if not file_name:
            file_name = file_info.get('file_name', file_id)

        # 选择保存位置
        save_path, _ = QFileDialog.getSaveFileName(
            self, "保存文件", file_name, "所有文件 (*)"
        )
        if not save_path:
            return

        # 开始下载
        self.file_transfer_manager.download_file(
            file_id,
            save_path,
            self.private_key if is_encrypted else None,
            user_id=str(self.user_id)
        )

    def fetch_public_key(self, user_id: str):
        """获取用户公钥"""
        if user_id in self.public_keys_cache:
            return

        # 启动工作线程获取公钥
        self.pkey_thread = QThread()
        self.pkey_worker = GetPublicKeyWorker(self.token, user_id)
        self.pkey_worker.moveToThread(self.pkey_thread)
        self.pkey_thread.started.connect(self.pkey_worker.run)
        self.pkey_worker.finished.connect(lambda uid, pk: self.on_public_key_fetched(uid, pk))
        self.pkey_worker.finished.connect(self.pkey_thread.quit)
        self.pkey_worker.finished.connect(self.pkey_worker.deleteLater)
        self.pkey_thread.finished.connect(self.pkey_thread.deleteLater)
        self.pkey_thread.start()

    def on_public_key_fetched(self, user_id: str, public_key: str):
        """公钥获取完成"""
        if public_key:
            self.public_keys_cache[user_id] = public_key


# ==================== 文件传输和 Emoji 方法 ====================



class LoadGroupMembersWorker(QObject):
    finished = Signal(list, str, object)  # members list, current_user_role, group_data

    def __init__(self, token, group_id, refresh_token=None):
        super().__init__()
        self.token = token
        self.group_id = group_id
        self.refresh_token = refresh_token

    def run(self):
        from core.api_client import APIClient
        api = APIClient(self.token)
        api.set_refresh_token(self.refresh_token)
        result = api.group_detail(self.group_id)
        if result.get('success'):
            members = result['data'].get('members', [])
            my_role = result['data'].get('role')  # 当前用户在群中的角色
            self.finished.emit(members, my_role, result['data'])
        else:
            self.finished.emit([], '', None)



