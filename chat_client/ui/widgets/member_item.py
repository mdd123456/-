from PySide6.QtWidgets import *
from PySide6.QtCore import *
from PySide6.QtGui import *

class MemberItemWidget(QWidget):
    remove_requested = Signal(str, str)  # group_id, user_id

    def __init__(self, member_data, current_user_role, group_id, token, current_user_id):
        super().__init__()
        self.member_data = member_data
        self.current_user_role = current_user_role
        self.group_id = group_id
        self.token = token
        self.current_user_id = current_user_id
        self.user_id = member_data['user_id']
        self.role = member_data['role']  # 该成员的群内角色
        self.setup_ui()

    def setup_ui(self):
        layout = QHBoxLayout(self)
        layout.setContentsMargins(5, 5, 5, 5)

        # 头像（首字母）
        avatar = QLabel()
        avatar.setFixedSize(36, 36)
        avatar.setStyleSheet(
            "border-radius: 18px; background-color: #2196F3; color: white; font-size: 16px; qproperty-alignment: AlignCenter;")
        avatar.setText(self.member_data['nickname'][0].upper())
        layout.addWidget(avatar)

        # 信息
        info_layout = QVBoxLayout()
        name_label = QLabel(self.member_data['nickname'])
        role_text = self.get_role_text(self.role)
        role_label = QLabel(role_text)
        role_label.setStyleSheet("color: #666; font-size: 11px;")
        info_layout.addWidget(name_label)
        info_layout.addWidget(role_label)
        layout.addLayout(info_layout)

        layout.addStretch()

        # 移除按钮逻辑
        if self.current_user_role in ['owner', 'admin'] and str(self.user_id) != str(self.current_user_id):
            can_remove = False
            if self.current_user_role == 'owner':
                can_remove = True  # 群主可以移除任何人
            elif self.current_user_role == 'admin' and self.role == 'member':
                can_remove = True  # 管理员只能移除普通成员
            
            if can_remove:
                remove_btn = QPushButton("移除")
                remove_btn.setFixedSize(50, 28)
                remove_btn.setStyleSheet("background-color: #f44336; color: white; border-radius: 3px;")
                remove_btn.clicked.connect(self.on_remove_clicked)
                layout.addWidget(remove_btn)

    def get_role_text(self, role):
        return {'owner': '群主', 'admin': '管理员', 'member': '成员'}.get(role, role)

    def on_remove_clicked(self):
        reply = QMessageBox.question(self, "确认", f"确定移除成员 {self.member_data['nickname']}？")
        if reply == QMessageBox.Yes:
            self.remove_requested.emit(self.group_id, str(self.user_id))