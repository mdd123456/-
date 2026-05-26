"""
文件消息组件 - 显示文件类型的消息
"""
from PySide6.QtWidgets import (
    QWidget, QHBoxLayout, QVBoxLayout, QLabel, 
    QPushButton, QProgressBar, QFrame
)
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QFont, QCursor

from core.file_transfer import FilePicker


class FileMessageWidget(QFrame):
    """
    文件消息显示组件
    
    支持：
    1. 显示文件图标、名称、大小
    2. 显示传输进度
    3. 下载/打开按钮
    """
    
    download_requested = Signal(str)  # file_id
    open_requested = Signal(str)      # file_path
    
    def __init__(self, file_info: dict, is_sender: bool = False, parent=None):
        super().__init__(parent)
        self.file_info = file_info
        self.is_sender = is_sender
        self.is_downloaded = False
        self.local_path = None
        
        self.setup_ui()
    
    def setup_ui(self):
        # 设置样式
        bg_color = "#DCF8C6" if self.is_sender else "#FFFFFF"
        self.setStyleSheet(f"""
            FileMessageWidget {{
                background-color: {bg_color};
                border-radius: 12px;
                border: 1px solid #e0e0e0;
            }}
        """)
        
        layout = QHBoxLayout(self)
        layout.setContentsMargins(12, 10, 12, 10)
        layout.setSpacing(12)
        
        # 文件图标
        file_name = self.file_info.get('file_name', '未知文件')
        self.icon_label = QLabel(FilePicker.get_file_icon(file_name))
        self.icon_label.setFont(QFont("Segoe UI Emoji", 32))
        self.icon_label.setFixedSize(48, 48)
        self.icon_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.icon_label)
        
        # 文件信息
        info_layout = QVBoxLayout()
        info_layout.setSpacing(4)
        
        # 文件名
        self.name_label = QLabel(file_name)
        self.name_label.setFont(QFont("Microsoft YaHei", 11, QFont.Medium))
        self.name_label.setStyleSheet("color: #333;")
        self.name_label.setWordWrap(True)
        self.name_label.setMaximumWidth(200)
        info_layout.addWidget(self.name_label)
        
        # 文件大小
        file_size = self.file_info.get('file_size', 0)
        size_text = FilePicker.format_file_size(file_size)
        
        # 加密标识
        is_encrypted = self.file_info.get('is_encrypted', False)
        if is_encrypted:
            size_text += " 🔒"
        
        self.size_label = QLabel(size_text)
        self.size_label.setFont(QFont("Microsoft YaHei", 9))
        self.size_label.setStyleSheet("color: #999;")
        info_layout.addWidget(self.size_label)
        
        # 进度条（默认隐藏）
        self.progress_bar = QProgressBar()
        self.progress_bar.setMaximumHeight(4)
        self.progress_bar.setTextVisible(False)
        self.progress_bar.setStyleSheet("""
            QProgressBar {
                border: none;
                background-color: #e0e0e0;
                border-radius: 2px;
            }
            QProgressBar::chunk {
                background-color: #2196F3;
                border-radius: 2px;
            }
        """)
        self.progress_bar.setVisible(False)
        info_layout.addWidget(self.progress_bar)
        
        layout.addLayout(info_layout, stretch=1)
        
        # 操作按钮
        self.action_btn = QPushButton()
        self.action_btn.setFixedSize(36, 36)
        self.action_btn.setCursor(QCursor(Qt.PointingHandCursor))
        self.action_btn.setStyleSheet("""
            QPushButton {
                border: none;
                border-radius: 18px;
                background-color: #2196F3;
                color: white;
                font-size: 16px;
            }
            QPushButton:hover {
                background-color: #1976D2;
            }
        """)
        self.update_action_button()
        self.action_btn.clicked.connect(self.on_action_clicked)
        layout.addWidget(self.action_btn)
    
    def update_action_button(self):
        """更新操作按钮状态"""
        if self.is_sender:
            # 发送方显示打开按钮
            self.action_btn.setText("📂")
            self.action_btn.setToolTip("打开文件")
        elif self.is_downloaded:
            # 已下载显示打开按钮
            self.action_btn.setText("📂")
            self.action_btn.setToolTip("打开文件")
        else:
            # 未下载显示下载按钮
            self.action_btn.setText("⬇️")
            self.action_btn.setToolTip("下载文件")
    
    def on_action_clicked(self):
        """操作按钮点击"""
        if self.is_sender or self.is_downloaded:
            # 打开文件
            if self.local_path:
                self.open_requested.emit(self.local_path)
            else:
                # 需要下载
                file_id = self.file_info.get('file_id')
                if file_id:
                    self.download_requested.emit(file_id)
        else:
            # 下载文件
            file_id = self.file_info.get('file_id')
            if file_id:
                self.download_requested.emit(file_id)
    
    def set_progress(self, progress: int):
        """设置下载进度"""
        self.progress_bar.setVisible(True)
        self.progress_bar.setValue(progress)
        
        if progress >= 100:
            self.progress_bar.setVisible(False)
    
    def set_downloaded(self, local_path: str):
        """设置已下载状态"""
        self.is_downloaded = True
        self.local_path = local_path
        self.update_action_button()


class FileUploadWidget(QWidget):
    """
    文件上传进度组件
    
    显示在上传中的文件
    """
    cancel_requested = Signal()
    
    def __init__(self, file_name: str, file_size: int, parent=None):
        super().__init__(parent)
        self.file_name = file_name
        self.file_size = file_size
        self.setup_ui()
    
    def setup_ui(self):
        self.setStyleSheet("""
            FileUploadWidget {
                background-color: #f5f5f5;
                border-radius: 8px;
                border: 1px solid #e0e0e0;
            }
        """)
        
        layout = QHBoxLayout(self)
        layout.setContentsMargins(10, 8, 10, 8)
        layout.setSpacing(10)
        
        # 文件图标
        icon_label = QLabel(FilePicker.get_file_icon(self.file_name))
        icon_label.setFont(QFont("Segoe UI Emoji", 24))
        layout.addWidget(icon_label)
        
        # 信息
        info_layout = QVBoxLayout()
        info_layout.setSpacing(2)
        
        name_label = QLabel(self.file_name)
        name_label.setFont(QFont("Microsoft YaHei", 10))
        name_label.setStyleSheet("color: #333;")
        info_layout.addWidget(name_label)
        
        # 进度条
        self.progress_bar = QProgressBar()
        self.progress_bar.setMaximumHeight(4)
        self.progress_bar.setTextVisible(False)
        self.progress_bar.setStyleSheet("""
            QProgressBar {
                border: none;
                background-color: #e0e0e0;
                border-radius: 2px;
            }
            QProgressBar::chunk {
                background-color: #4CAF50;
                border-radius: 2px;
            }
        """)
        info_layout.addWidget(self.progress_bar)
        
        # 状态标签
        self.status_label = QLabel(f"0% · {FilePicker.format_file_size(self.file_size)}")
        self.status_label.setFont(QFont("Microsoft YaHei", 9))
        self.status_label.setStyleSheet("color: #999;")
        info_layout.addWidget(self.status_label)
        
        layout.addLayout(info_layout, stretch=1)
        
        # 取消按钮
        cancel_btn = QPushButton("✕")
        cancel_btn.setFixedSize(28, 28)
        cancel_btn.setCursor(QCursor(Qt.PointingHandCursor))
        cancel_btn.setStyleSheet("""
            QPushButton {
                border: none;
                border-radius: 14px;
                background-color: transparent;
                color: #999;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #ffebee;
                color: #f44336;
            }
        """)
        cancel_btn.clicked.connect(self.cancel_requested.emit)
        layout.addWidget(cancel_btn)
    
    def set_progress(self, progress: int):
        """更新进度"""
        self.progress_bar.setValue(progress)
        self.status_label.setText(f"{progress}% · {FilePicker.format_file_size(self.file_size)}")


class ImageMessageWidget(QFrame):
    """
    图片消息组件
    
    显示图片预览，点击可查看大图
    """
    
    clicked = Signal()
    
    def __init__(self, image_path: str, is_sender: bool = False, parent=None):
        super().__init__(parent)
        self.image_path = image_path
        self.is_sender = is_sender
        self.setup_ui()
    
    def setup_ui(self):
        bg_color = "#DCF8C6" if self.is_sender else "#FFFFFF"
        self.setStyleSheet(f"""
            ImageMessageWidget {{
                background-color: {bg_color};
                border-radius: 12px;
                border: 1px solid #e0e0e0;
            }}
        """)
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(4, 4, 4, 4)
        
        # 图片标签
        self.image_label = QLabel()
        self.image_label.setFixedSize(200, 150)
        self.image_label.setAlignment(Qt.AlignCenter)
        self.image_label.setStyleSheet("""
            QLabel {
                background-color: #f0f0f0;
                border-radius: 8px;
            }
        """)
        self.image_label.setCursor(QCursor(Qt.PointingHandCursor))
        self.image_label.setText("🖼️ 图片")
        self.image_label.setFont(QFont("Segoe UI Emoji", 48))
        self.image_label.mousePressEvent = lambda e: self.clicked.emit()
        
        layout.addWidget(self.image_label)


# 消息类型映射
MESSAGE_TYPE_WIDGETS = {
    'text': None,  # 使用默认文本显示
    'file': FileMessageWidget,
    'image': ImageMessageWidget,
}


def create_message_widget(message_data: dict, is_sender: bool = False, parent=None) -> QWidget:
    """
    根据消息类型创建对应的消息组件
    
    Args:
        message_data: 消息数据
        is_sender: 是否是发送方
        parent: 父组件
        
    Returns:
        对应的消息组件
    """
    msg_type = message_data.get('message_type', 'text')
    
    if msg_type == 'file':
        return FileMessageWidget(message_data, is_sender, parent)
    elif msg_type == 'image':
        return ImageMessageWidget(message_data.get('file_url'), is_sender, parent)
    else:
        # 文本消息返回 None，使用默认显示方式
        return None
