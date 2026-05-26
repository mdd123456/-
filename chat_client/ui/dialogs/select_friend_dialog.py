from PySide6.QtWidgets import *
from PySide6.QtCore import *
from PySide6.QtGui import *
from core.api_client import APIClient


class LoadFriendsWorker(QObject):
    """异步加载好友列表的工作线程"""
    finished = Signal(list)

    def __init__(self, token):
        super().__init__()
        self.token = token

    def run(self):
        api = APIClient(self.token)
        result = api.friend_list()
        if result.get('success'):
            self.finished.emit(result['data'])
        else:
            self.finished.emit([])


class FriendSelectItemWidget(QWidget):
    """好友列表项组件（显示头像、昵称）"""
    def __init__(self, friend_data):
        super().__init__()
        self.friend_data = friend_data
        self.setup_ui()

    def setup_ui(self):
        layout = QHBoxLayout(self)
        layout.setContentsMargins(5, 5, 5, 5)

        # 头像（首字母）
        avatar = QLabel()
        avatar.setFixedSize(36, 36)
        avatar.setStyleSheet("""
            border-radius: 18px;
            background-color: #2196F3;
            color: white;
            font-size: 16px;
            qproperty-alignment: AlignCenter;
        """)
        avatar.setText(self.friend_data['nickname'][0].upper())
        layout.addWidget(avatar)

        # 昵称
        name_label = QLabel(self.friend_data['nickname'])
        name_label.setStyleSheet("font-size: 14px;")
        layout.addWidget(name_label)

        layout.addStretch()


class SelectFriendDialog(QDialog):
    """选择好友对话框，返回选中的好友ID"""
    def __init__(self, token, parent=None):
        super().__init__(parent)
        self.token = token
        self.selected_friend_id = None  # 存储选中的好友ID
        self.setWindowTitle("选择好友")
        self.setFixedSize(400, 500)
        self.setup_ui()
        self.load_friends()

    def setup_ui(self):
        layout = QVBoxLayout(self)

        # 搜索框（可选，可过滤好友列表）
        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("搜索好友...")
        self.search_edit.textChanged.connect(self.filter_friends)
        layout.addWidget(self.search_edit)

        # 好友列表
        self.friend_list = QListWidget()
        self.friend_list.setSelectionMode(QAbstractItemView.SingleSelection)
        self.friend_list.itemClicked.connect(self.on_item_clicked)
        layout.addWidget(self.friend_list, stretch=1)

        # 按钮
        btn_layout = QHBoxLayout()
        self.ok_btn = QPushButton("确定")
        self.ok_btn.clicked.connect(self.accept)
        self.ok_btn.setEnabled(False)  # 初始禁用
        cancel_btn = QPushButton("取消")
        cancel_btn.clicked.connect(self.reject)
        btn_layout.addStretch()
        btn_layout.addWidget(self.ok_btn)
        btn_layout.addWidget(cancel_btn)
        layout.addLayout(btn_layout)

        # 加载提示
        self.loading_label = QLabel("加载好友列表...")
        self.loading_label.setAlignment(Qt.AlignCenter)
        self.friend_list.addItem(QListWidgetItem())
        self.friend_list.setItemWidget(self.friend_list.item(0), self.loading_label)

    def load_friends(self):
        """异步加载好友列表"""
        self.thread = QThread()
        self.worker = LoadFriendsWorker(self.token)
        self.worker.moveToThread(self.thread)
        self.thread.started.connect(self.worker.run)
        self.worker.finished.connect(self.on_friends_loaded)
        self.worker.finished.connect(self.thread.quit)
        self.worker.finished.connect(self.worker.deleteLater)
        self.thread.finished.connect(self.thread.deleteLater)
        self.thread.start()

    def on_friends_loaded(self, friends):
        self.friend_list.clear()
        if not friends:
            item = QListWidgetItem("暂无好友")
            item.setTextAlignment(Qt.AlignCenter)
            self.friend_list.addItem(item)
            return

        self.all_friends = friends  # 保存全部好友，用于搜索过滤
        self.display_friends(friends)

    def display_friends(self, friends):
        """显示好友列表（可过滤）"""
        self.friend_list.clear()
        for friend in friends:
            item = QListWidgetItem()
            widget = FriendSelectItemWidget(friend)
            item.setSizeHint(widget.sizeHint())
            item.setData(Qt.UserRole, friend)  # 存储完整数据
            self.friend_list.addItem(item)
            self.friend_list.setItemWidget(item, widget)

    def filter_friends(self, keyword):
        """根据关键词过滤好友列表"""
        if not hasattr(self, 'all_friends'):
            return
        if not keyword.strip():
            self.display_friends(self.all_friends)
            return
        filtered = [f for f in self.all_friends if keyword.lower() in f['nickname'].lower() or keyword.lower() in f.get('email', '').lower()]
        self.display_friends(filtered)

    def on_item_clicked(self, item):
        """选中好友时记录其ID并启用确定按钮"""
        friend_data = item.data(Qt.UserRole)
        if friend_data:
            # 兼容不同 API 返回的字段名
            self.selected_friend_id = friend_data.get('user_id') or friend_data.get('id')
            self.ok_btn.setEnabled(True)
        else:
            self.selected_friend_id = None
            self.ok_btn.setEnabled(False)