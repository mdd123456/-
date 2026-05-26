# ui/widgets/request_item.py
from PySide6.QtWidgets import QWidget, QHBoxLayout, QVBoxLayout, QLabel, QPushButton
from PySide6.QtCore import Qt, Signal
import functools

class PendingRequestItemWidget(QWidget):
    accepted = Signal(str, str)   # (friendship_id, sender_id)
    rejected = Signal(str, str)   # (friendship_id, sender_id)

    def __init__(self, request_data):
        super().__init__()
        print("PendingRequestItemWidget created for:", request_data.get('sender_nickname'))
        self.friendship_id = str(request_data.get('id', ''))
        self.sender_id = str(request_data.get('sender_id', ''))
        self.sender_nickname = request_data.get('sender_nickname', '未知用户')
        self.created_at = request_data.get('created_at', '')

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
        first_char = self.sender_nickname[0].upper() if self.sender_nickname else "?"
        avatar.setText(first_char)
        layout.addWidget(avatar)

        # 信息区域
        info_layout = QVBoxLayout()
        name_label = QLabel(self.sender_nickname)
        name_label.setStyleSheet("font-weight: bold;")
        time_label = QLabel(f"请求时间: {self.created_at}")
        time_label.setStyleSheet("color: #666; font-size: 11px;")
        time_label.setFixedHeight(50)
        info_layout.addWidget(name_label)
        info_layout.addWidget(time_label)
        layout.addLayout(info_layout)

        layout.addStretch()

        # 接受按钮
        accept_btn = QPushButton("接受")
        accept_btn.setStyleSheet("background-color: #4CAF50; color: white; border-radius: 3px; padding: 5px 10px;")
        # 修复：使用 functools.partial 替代 lambda，避免闭包问题
        accept_btn.clicked.connect(functools.partial(self._on_accept_clicked))
        layout.addWidget(accept_btn)

        # 拒绝按钮
        reject_btn = QPushButton("拒绝")
        reject_btn.setStyleSheet("background-color: #f44336; color: white; border-radius: 3px; padding: 5px 10px;")
        # 修复：使用 functools.partial 替代 lambda
        reject_btn.clicked.connect(functools.partial(self._on_reject_clicked))
        layout.addWidget(reject_btn)
    
    def _on_accept_clicked(self):
        """接受按钮点击处理"""
        # 禁用按钮防止重复点击
        self.setEnabled(False)
        self.accepted.emit(self.friendship_id, self.sender_id)
    
    def _on_reject_clicked(self):
        """拒绝按钮点击处理"""
        # 禁用按钮防止重复点击
        self.setEnabled(False)
        self.rejected.emit(self.friendship_id, self.sender_id)