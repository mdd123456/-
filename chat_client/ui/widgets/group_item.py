from PySide6.QtWidgets import QWidget, QHBoxLayout, QVBoxLayout, QLabel
from PySide6.QtCore import Qt

class GroupListItemWidget(QWidget):
    def __init__(self, group_data):
        super().__init__()
        self.group_data = group_data
        self.setup_ui()

    def setup_ui(self):
        layout = QHBoxLayout(self)
        layout.setContentsMargins(10, 8, 10, 8)
        layout.setSpacing(10)

        # 群头像（使用群名称首字母）
        avatar = QLabel()
        avatar.setFixedSize(40, 40)
        avatar.setStyleSheet("""
            border-radius: 20px;
            background-color: #FF9800;
            color: white;
            font-size: 16px;
            font-weight: bold;
            qproperty-alignment: AlignCenter;
        """)
        first_char = self.group_data['name'][0].upper() if self.group_data['name'] else "G"
        avatar.setText(first_char)
        layout.addWidget(avatar)

        # 右侧信息
        info_layout = QVBoxLayout()
        info_layout.setSpacing(2)

        # 群名称
        name_label = QLabel(self.group_data['name'])
        name_label.setStyleSheet("font-size: 14px; font-weight: 500;")
        info_layout.addWidget(name_label)

        # 成员数/公告预览
        member_count = self.group_data.get('member_count', 0)
        sub_text = f"{member_count}人" if member_count else ""
        sub_label = QLabel(sub_text)
        sub_label.setStyleSheet("color: #666; font-size: 11px;")
        sub_label.setFixedHeight(50)
        info_layout.addWidget(sub_label)

        layout.addLayout(info_layout)

        # 角色标识（群主/管理员）
        role = self.group_data.get('role')
        if role == 'owner':
            role_label = QLabel("👑")
            role_label.setStyleSheet("color: #FF9800; font-size: 14px;")
            layout.addWidget(role_label)
        elif role == 'admin':
            role_label = QLabel("⚙️")
            role_label.setStyleSheet("color: #2196F3; font-size: 14px;")
            layout.addWidget(role_label)

    def update_unread_count(self, count):
        """预留：更新未读消息数"""
        pass