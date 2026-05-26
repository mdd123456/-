from PySide6.QtWidgets import QWidget, QHBoxLayout, QVBoxLayout, QLabel
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont

class FriendListItemWidget(QWidget):
    def __init__(self, friend_data):
        super().__init__()
        self.friend_data = friend_data
        self.setup_ui()

    def setup_ui(self):
        layout = QHBoxLayout(self)
        layout.setContentsMargins(10, 8, 10, 8)
        layout.setSpacing(10)

        # 头像（首字母）
        avatar = QLabel()
        avatar.setFixedSize(40, 40)
        avatar.setStyleSheet("""
            border-radius: 20px;
            background-color: #2196F3;
            color: white;
            font-size: 16px;
            font-weight: bold;
            qproperty-alignment: AlignCenter;
        """)
        first_char = self.friend_data['nickname'][0].upper() if self.friend_data['nickname'] else "?"
        avatar.setText(first_char)
        layout.addWidget(avatar)

        # 右侧信息
        info_layout = QVBoxLayout()
        info_layout.setSpacing(2)

        # 第一行：昵称 + 在线状态
        top_layout = QHBoxLayout()
        name_label = QLabel(self.friend_data['nickname'])
        name_label.setStyleSheet("font-size: 14px; font-weight: 500;")
        top_layout.addWidget(name_label)

        # 在线状态指示器
        self.status_label = QLabel()
        self.status_label.setFixedSize(8, 8)
        self.status_label.setStyleSheet("border-radius: 4px;")
        self.status_label.setObjectName("friendStatusLabel")
        self.update_status(self.friend_data.get('is_online', False))
        top_layout.addWidget(self.status_label)
        top_layout.addStretch()

        info_layout.addLayout(top_layout)

        # 第二行：未读消息计数（可选）
        self.unread_label = QLabel("")
        self.unread_label.setStyleSheet("color: #ff4444; font-size: 11px;")
        self.unread_label.setFixedHeight(50)
        info_layout.addWidget(self.unread_label)

        layout.addLayout(info_layout)

    def update_status(self, is_online):
        """更新在线状态显示"""
        color = "#4CAF50" if is_online else "#999999"
        self.status_label.setStyleSheet(f"border-radius: 4px; background-color: {color};")

    def set_unread_count(self, count):
        """设置未读消息数"""
        if count > 0:
            self.unread_label.setText(f"{count}条未读")
        else:
            self.unread_label.setText("")