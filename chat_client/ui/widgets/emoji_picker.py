"""
Emoji 选择器组件
支持：
1. 分类显示 Emoji
2. 最近使用
3. 搜索
4. 点击插入
"""
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
    QPushButton, QLineEdit, QLabel, QScrollArea,
    QFrame, QSizePolicy, QTabWidget, QStackedWidget
)
from PySide6.QtCore import Qt, Signal, QSize
from PySide6.QtGui import QFont, QCursor

import json
import os


class EmojiButton(QPushButton):
    """Emoji 按钮"""
    
    def __init__(self, emoji: str, parent=None):
        super().__init__(emoji, parent)
        self.emoji = emoji
        self.setFixedSize(40, 40)
        self.setFont(QFont("Segoe UI Emoji", 16))
        self.setCursor(QCursor(Qt.PointingHandCursor))
        self.setStyleSheet("""
            EmojiButton {
                border: none;
                border-radius: 6px;
                background-color: transparent;
            }
            EmojiButton:hover {
                background-color: #e0e0e0;
            }
            EmojiButton:pressed {
                background-color: #d0d0d0;
            }
        """)


class EmojiCategory(QWidget):
    """Emoji 分类面板"""
    
    emoji_clicked = Signal(str)
    
    def __init__(self, emojis: list, category_name: str = "", parent=None):
        super().__init__(parent)
        self.emojis = emojis
        self.category_name = category_name
        self.setup_ui()
    
    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(10)
        
        # 分类标题
        if self.category_name:
            title = QLabel(self.category_name)
            title.setStyleSheet("font-weight: bold; color: #666; font-size: 12px;")
            layout.addWidget(title)
        
        # Emoji 网格
        grid = QGridLayout()
        grid.setSpacing(5)
        
        row, col = 0, 0
        max_cols = 8
        
        for emoji in self.emojis:
            btn = EmojiButton(emoji)
            btn.clicked.connect(lambda checked, e=emoji: self.emoji_clicked.emit(e))
            grid.addWidget(btn, row, col)
            
            col += 1
            if col >= max_cols:
                col = 0
                row += 1
        
        layout.addLayout(grid)
        layout.addStretch()


class EmojiPicker(QWidget):
    """
    Emoji 选择器
    
    使用示例：
        picker = EmojiPicker()
        picker.emoji_selected.connect(self.insert_emoji)
        picker.show()
    """
    
    emoji_selected = Signal(str)
    
    # Emoji 分类数据
    EMOJI_CATEGORIES = {
        "常用": [
            "😀", "😃", "😄", "😁", "😆", "😅", "🤣", "😂",
            "🙂", "🙃", "😉", "😊", "😇", "🥰", "😍", "🤩",
            "😘", "😗", "☺️", "😚", "😙", "🥲", "😋", "😛",
            "😜", "🤪", "😝", "🤑", "🤗", "🤭", "🤫", "🤔",
            "🤐", "🤨", "😐", "😑", "😶", "😏", "😒", "🙄",
            "😬", "🤥", "😌", "😔", "😪", "🤤", "😴", "😷",
            "🤒", "🤕", "🤢", "🤮", "🤧", "🥵", "🥶", "🥴",
            "😵", "🤯", "🤠", "🥳", "🥸", "😎", "🤓", "🧐",
        ],
        "表情": [
            "😀", "😃", "😄", "😁", "😆", "😅", "😂", "🤣",
            "😊", "😇", "🙂", "🙃", "😉", "😌", "😍", "🥰",
            "😘", "😗", "😙", "😚", "😋", "😛", "😝", "😜",
            "🤪", "🤨", "🧐", "🤓", "😎", "🥸", "🤩", "🥳",
            "😏", "😒", "😞", "😔", "😟", "😕", "🙁", "☹️",
            "😣", "😖", "😫", "😩", "🥺", "😢", "😭", "😤",
            "😠", "😡", "🤬", "🤯", "😳", "🥵", "🥶", "😱",
            "😨", "😰", "😥", "😓", "🤗", "🤔", "🤭", "🤫",
        ],
        "手势": [
            "👍", "👎", "👌", "🤌", "🤏", "✌️", "🤞", "🤟",
            "🤘", "🤙", "👈", "👉", "👆", "🖕", "👇", "☝️",
            "👋", "🤚", "🖐️", "✋", "🖖", "👏", "🙌", "👐",
            "🤲", "🙏", "✍️", "💅", "🤳", "💪", "🦾", "🦿",
            "🦵", "🦶", "👂", "🦻", "👃", "🧠", "🫀", "🫁",
            "🦷", "🦴", "👀", "👁️", "👅", "👄", "💋", "🩸",
        ],
        "动物": [
            "🐶", "🐱", "🐭", "🐹", "🐰", "🦊", "🐻", "🐼",
            "🐨", "🐯", "🦁", "🐮", "🐷", "🐽", "🐸", "🐵",
            "🙈", "🙉", "🙊", "🐒", "🐔", "🐧", "🐦", "🐤",
            "🐣", "🐥", "🦆", "🦅", "🦉", "🦇", "🐺", "🐗",
            "🐴", "🦄", "🐝", "🐛", "🦋", "🐌", "🐞", "🐜",
            "🦟", "🦗", "🕷️", "🕸️", "🦂", "🐢", "🐍", "🦎",
            "🦖", "🦕", "🐙", "🦑", "🦐", "🦞", "🦀", "🐡",
            "🐠", "🐟", "🐬", "🐳", "🐋", "🦈", "🐊", "🐅",
        ],
        "食物": [
            "🍏", "🍎", "🍐", "🍊", "🍋", "🍌", "🍉", "🍇",
            "🍓", "🫐", "🍈", "🍒", "🍑", "🍍", "🥝", "🥥",
            "🥑", "🍆", "🥔", "🥕", "🌽", "🌶️", "🫑", "🥒",
            "🥬", "🥦", "🧄", "🧅", "🍄", "🥜", "🌰", "🍞",
            "🥐", "🥖", "🥨", "🥯", "🥞", "🧇", "🧀", "🍖",
            "🍗", "🥩", "🥓", "🍔", "🍟", "🍕", "🌭", "🥪",
            "🌮", "🌯", "🫔", "🥙", "🧆", "🥚", "🍳", "🥘",
            "🍲", "🛎️", "🍿", "🧈", "🧂", "🥫", "🍱", "🍘",
        ],
        "活动": [
            "⚽", "🏀", "🏈", "⚾", "🥎", "🎾", "🏐", "🏉",
            "🥏", "🎱", "🪀", "🏓", "🏸", "🏒", "🏑", "🥍",
            "🏏", "🥅", "⛳", "🪁", "🏹", "🎣", "🤿", "🥊",
            "🥋", "⛸️", "🎿", "🛷", "⛷️", "🏂", "🪂", "🏋️",
            "🤼", "🤸", "⛹️", "🤺", "🤾", "🏌️", "🏇", "🧘",
            "🏄", "🏊", "🤽", "🚣", "🧗", "🚵", "🚴", "🏆",
            "🥇", "🥈", "🥉", "🏅", "🎖️", "🏵️", "🎗️", "🎫",
            "🎟️", "🎪", "🤹", "🎭", "🩰", "🎨", "🎬", "🎤",
        ],
        "物品": [
            "💼", "📁", "📂", "🗂️", "📅", "📆", "🗒️", "🗓️",
            "📇", "📈", "📉", "📊", "📋", "📌", "📍", "📎",
            "🖇️", "📏", "📐", "✂️", "🗃️", "🗄️", "🗑️", "🔒",
            "🔓", "🔏", "🔐", "🔑", "🗝️", "🔨", "🪓", "⛏️",
            "⚒️", "🛠️", "🗡️", "⚔️", "🔫", "🏹", "🛡️", "🔧",
            "🔩", "⚙️", "🗜️", "⚖️", "🦯", "🔗", "⛓️", "🧰",
            "🧲", "🧪", "🧫", "🧬", "🔬", "🔭", "📡", "💉",
            "🩸", "💊", "🩹", "🩺", "🌡️", "🚽", "🚰", "🚿",
        ],
        "符号": [
            "❤️", "🧡", "💛", "💚", "💙", "💜", "🖤", "🤍",
            "🤎", "💔", "❣️", "💕", "💞", "💓", "💗", "💖",
            "💘", "💝", "💟", "☮️", "✝️", "☪️", "🕉️", "☸️",
            "✡️", "🔯", "🕎", "☯️", "☦️", "🛐", "⛎", "♈",
            "♉", "♊", "♋", "♌", "♍", "♎", "♏", "♐",
            "♑", "♒", "♓", "🆔", "⚛️", "🉑", "☢️", "☣️",
            "📴", "📳", "🈶", "🈚", "🈸", "🈺", "🈷️", "✴️",
            "🆚", "💮", "🉐", "㊙️", "㊗️", "🈴", "🈵", "🈹",
        ],
    }
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.recent_emojis = []  # 最近使用的 Emoji
        self.max_recent = 20
        self.setup_ui()
    
    def setup_ui(self):
        self.setWindowTitle("选择 Emoji")
        self.setFixedSize(400, 450)
        self.setStyleSheet("""
            EmojiPicker {
                background-color: white;
                border: 1px solid #ddd;
                border-radius: 8px;
            }
        """)
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(10)
        
        # 搜索框
        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("🔍 搜索 Emoji...")
        self.search_edit.setStyleSheet("""
            QLineEdit {
                border: 1px solid #ddd;
                border-radius: 20px;
                padding: 8px 15px;
                font-size: 14px;
            }
            QLineEdit:focus {
                border-color: #2196F3;
            }
        """)
        self.search_edit.textChanged.connect(self.on_search)
        layout.addWidget(self.search_edit)
        
        # 分类标签页
        self.tab_widget = QTabWidget()
        self.tab_widget.setStyleSheet("""
            QTabWidget::pane {
                border: none;
                background-color: #f5f5f5;
                border-radius: 8px;
            }
            QTabBar::tab {
                padding: 8px 12px;
                margin-right: 2px;
                border-radius: 4px;
            }
            QTabBar::tab:selected {
                background-color: #2196F3;
                color: white;
            }
            QTabBar::tab:hover:!selected {
                background-color: #e0e0e0;
            }
        """)
        
        # 创建分类页面
        self.category_widgets = {}
        
        # 最近使用
        if self.recent_emojis:
            recent_widget = EmojiCategory(self.recent_emojis, "最近使用")
            recent_widget.emoji_clicked.connect(self.on_emoji_clicked)
            self.tab_widget.addTab(recent_widget, "🕐")
            self.category_widgets["最近"] = recent_widget
        
        # 其他分类
        for category, emojis in self.EMOJI_CATEGORIES.items():
            widget = EmojiCategory(emojis, "")
            widget.emoji_clicked.connect(self.on_emoji_clicked)
            self.tab_widget.addTab(widget, category)
            self.category_widgets[category] = widget
        
        layout.addWidget(self.tab_widget)
        
        # 底部信息
        info_label = QLabel("点击 Emoji 插入到消息中")
        info_label.setStyleSheet("color: #999; font-size: 11px; text-align: center;")
        info_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(info_label)
    
    def on_emoji_clicked(self, emoji: str):
        """Emoji 被点击"""
        # 添加到最近使用
        self.add_to_recent(emoji)
        # 发射信号
        self.emoji_selected.emit(emoji)
        # 关闭选择器
        self.hide()
    
    def add_to_recent(self, emoji: str):
        """添加到最近使用"""
        if emoji in self.recent_emojis:
            self.recent_emojis.remove(emoji)
        self.recent_emojis.insert(0, emoji)
        self.recent_emojis = self.recent_emojis[:self.max_recent]
    
    def on_search(self, text: str):
        """搜索 Emoji"""
        if not text:
            # 显示所有分类
            for i in range(self.tab_widget.count()):
                self.tab_widget.setTabVisible(i, True)
            return
        
        # 搜索匹配的 Emoji
        matched = []
        for category, emojis in self.EMOJI_CATEGORIES.items():
            for emoji in emojis:
                if text.lower() in emoji:
                    matched.append(emoji)
        
        # 切换到第一个分类并显示结果
        if matched:
            # 这里可以实现搜索结果显示逻辑
            pass
    
    def popup(self, pos):
        """在指定位置显示"""
        self.move(pos)
        self.show()
        self.raise_()
        self.activateWindow()


class EmojiButtonWidget(QPushButton):
    """
    消息输入框的 Emoji 按钮
    
    使用示例：
        emoji_btn = EmojiButtonWidget()
        emoji_btn.emoji_selected.connect(self.insert_emoji_to_input)
    """
    
    emoji_selected = Signal(str)
    
    def __init__(self, parent=None):
        super().__init__("😀", parent)
        self.setFixedSize(36, 36)
        self.setFont(QFont("Segoe UI Emoji", 14))
        self.setCursor(QCursor(Qt.PointingHandCursor))
        self.setStyleSheet("""
            EmojiButtonWidget {
                border: none;
                border-radius: 18px;
                background-color: transparent;
            }
            EmojiButtonWidget:hover {
                background-color: #e3f2fd;
            }
        """)
        
        self.clicked.connect(self.show_picker)
        
        # 创建选择器
        self.picker = EmojiPicker()
        self.picker.emoji_selected.connect(self.emoji_selected)
    
    def show_picker(self):
        """显示 Emoji 选择器"""
        # 计算位置（在按钮下方显示）
        pos = self.mapToGlobal(self.rect().bottomLeft())
        pos.setY(pos.y() + 5)
        self.picker.popup(pos)
    
    def close_picker(self):
        """关闭选择器"""
        self.picker.hide()


# 常用 Emoji 快捷列表（用于工具栏）
QUICK_EMOJIS = [
    "😀", "😂", "🥰", "😍", "😘", "😊", "😉", "😎",
    "🤔", "😢", "😭", "😡", "👍", "👎", "👏", "🙏",
    "🎉", "🔥", "❤️", "💔", "💯", "🤣", "😅", "🥺",
]


class QuickEmojiBar(QWidget):
    """快捷 Emoji 工具栏"""
    
    emoji_clicked = Signal(str)
    show_more = Signal()
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()
    
    def setup_ui(self):
        layout = QHBoxLayout(self)
        layout.setContentsMargins(5, 2, 5, 2)
        layout.setSpacing(2)
        
        # 快捷 Emoji
        for emoji in QUICK_EMOJIS[:12]:  # 显示前12个
            btn = EmojiButton(emoji)
            btn.setFixedSize(32, 32)
            btn.setFont(QFont("Segoe UI Emoji", 14))
            btn.clicked.connect(lambda checked, e=emoji: self.emoji_clicked.emit(e))
            layout.addWidget(btn)
        
        layout.addStretch()
        
        # 更多按钮
        more_btn = QPushButton("➕")
        more_btn.setFixedSize(32, 32)
        more_btn.setFont(QFont("Segoe UI Emoji", 12))
        more_btn.setStyleSheet("""
            QPushButton {
                border: none;
                border-radius: 16px;
                background-color: #f0f0f0;
            }
            QPushButton:hover {
                background-color: #e0e0e0;
            }
        """)
        more_btn.clicked.connect(self.show_more.emit)
        layout.addWidget(more_btn)


if __name__ == "__main__":
    import sys
    from PySide6.QtWidgets import QApplication
    
    app = QApplication(sys.argv)
    
    # 测试 Emoji 选择器
    picker = EmojiPicker()
    picker.emoji_selected.connect(lambda e: print(f"Selected: {e}"))
    picker.show()
    
    sys.exit(app.exec())
