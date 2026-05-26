# ui/widgets/text_message_item.py
from PySide6.QtWidgets import QWidget, QHBoxLayout, QVBoxLayout, QLabel
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont

class TextMessageWidget(QWidget):
    def __init__(self, content: str, sender_name: str, timestamp: str, is_self: bool = False):
        super().__init__()
        self.content = content
        self.sender_name = sender_name
        self.timestamp = timestamp
        self.is_self = is_self
        self.setup_ui()

    def setup_ui(self):
        layout = QHBoxLayout(self)
        layout.setContentsMargins(10, 5, 10, 5)
        layout.setSpacing(8)

        # 对齐方向：自己发送靠右，对方发送靠左
        if self.is_self:
            layout.setAlignment(Qt.AlignRight)
            # 在右侧添加占位，使内容靠右
            layout.addStretch()
        else:
            # 对方消息：左侧显示头像占位
            avatar_label = QLabel(self.sender_name[0].upper() if self.sender_name else "?")
            avatar_label.setFixedSize(36, 36)
            avatar_label.setStyleSheet("""
                border-radius: 18px;
                background-color: #2196F3;
                color: white;
                font-size: 16px;
                font-weight: bold;
                qproperty-alignment: AlignCenter;
            """)
            layout.addWidget(avatar_label)

        # 内容气泡
        bubble_widget = QWidget()
        bubble_layout = QVBoxLayout(bubble_widget)
        bubble_layout.setContentsMargins(12, 8, 12, 8)
        bubble_layout.setSpacing(2)

        # 发送者姓名（对方消息才显示）
        if not self.is_self:
            name_label = QLabel(self.sender_name)
            name_label.setStyleSheet("font-weight: bold; color: #333;")
            bubble_layout.addWidget(name_label)

        # 消息内容（支持富文本）
        self.content_label = QLabel(self.content)
        self.content_label.setWordWrap(True)
        self.content_label.setTextFormat(Qt.RichText)
        self.content_label.setStyleSheet("color: #333; font-size: 14px;")
        bubble_layout.addWidget(self.content_label)

        # 时间
        time_label = QLabel(self.timestamp)
        time_label.setStyleSheet("color: #999; font-size: 10px;")
        time_label.setAlignment(Qt.AlignRight)
        bubble_layout.addWidget(time_label)

        # 气泡样式
        bg_color = "#DCF8C6" if self.is_self else "#FFFFFF"
        bubble_widget.setStyleSheet(f"""
            QWidget {{
                background-color: {bg_color};
                border-radius: 12px;
                border: 1px solid #e0e0e0;
            }}
        """)

        layout.addWidget(bubble_widget)

        if self.is_self:
            # 自己消息：右侧头像占位（可选）
            avatar_label = QLabel("我")
            avatar_label.setFixedSize(36, 36)
            avatar_label.setStyleSheet("""
                border-radius: 18px;
                background-color: #4CAF50;
                color: white;
                font-size: 16px;
                font-weight: bold;
                qproperty-alignment: AlignCenter;
            """)
            layout.addWidget(avatar_label)
        else:
            layout.addStretch()

    def update_content(self, new_content: str):
        self.content = new_content
        self.content_label.setText(self.content)
