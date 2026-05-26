# ui/add_friend_dialog.py
from PySide6.QtWidgets import *
from PySide6.QtCore import *
from PySide6.QtGui import *
from core.api_client import APIClient

class SearchUserWorker(QObject):
    finished = Signal(list)
    error = Signal(str)
    def __init__(self, token, keyword):
        super().__init__()
        self.token = token
        self.keyword = keyword
    def run(self):
        from core.api_client import APIClient
        api = APIClient(self.token)
        result = api.search_users(self.keyword)
        if result.get('success'):
            self.finished.emit(result['data'])
        else:
            self.error.emit(result.get('message', '搜索失败'))


class SendFriendRequestWorker(QObject):
    finished = Signal(bool, str)
    def __init__(self, token, friend_id):
        super().__init__()
        self.token = token
        self.friend_id = friend_id
    def run(self):
        from core.api_client import APIClient
        api = APIClient(self.token)
        result = api.send_friend_request(self.friend_id)
        if result.get('success'):
            self.finished.emit(True, '好友请求已发送')
        else:
            self.finished.emit(False, result.get('message', '发送失败'))

class AddFriendDialog(QDialog):
    # 定义信号：发送请求成功后通知主窗口刷新列表
    request_sent = Signal()
    def __init__(self, token, parent=None):
        super().__init__(parent)
        self.token = token  # 接收主窗口传入的Token
        self.api = APIClient()
        self.api.set_token(self.token)  # 关键：给API客户端设置鉴权Token
        self.selected_user = None
        self.setWindowTitle("添加好友")
        self.setMinimumSize(560, 420)
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        # 搜索区域
        search_layout = QHBoxLayout()
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("输入昵称或邮箱搜索（至少2个字符）")
        self.search_input.returnPressed.connect(self.do_search)
        self.search_btn = QPushButton("搜索")
        self.search_btn.clicked.connect(self.do_search)
        search_layout.addWidget(self.search_input)
        search_layout.addWidget(self.search_btn)
        layout.addLayout(search_layout)
        # 结果列表
        self.result_list = QListWidget()
        self.result_list.setStyleSheet("""
            QListWidget { border: 1px solid #ddd; border-radius: 4px; }
            QListWidget::item { border-bottom: 1px solid #eee; }
        """)
        self.result_list.setSpacing(6)
        layout.addWidget(self.result_list, stretch=1)
        # 按钮区域
        btn_layout = QHBoxLayout()
        self.add_btn = QPushButton("发送好友请求")
        self.add_btn.clicked.connect(self.send_request)
        self.add_btn.setEnabled(False)
        btn_layout.addStretch()
        btn_layout.addWidget(self.add_btn)
        self.close_btn = QPushButton("关闭")
        self.close_btn.clicked.connect(self.close)
        btn_layout.addWidget(self.close_btn)
        layout.addLayout(btn_layout)
        # 状态标签（统一变量名：msg_label）
        self.msg_label = QLabel()
        self.msg_label.setStyleSheet("color: #666; min-height: 20px;")
        layout.addWidget(self.msg_label)
        # 绑定列表选择事件
        self.result_list.itemSelectionChanged.connect(self.on_selection_changed)

    def do_search(self):
        keyword = self.search_input.text().strip()
        if len(keyword) < 2:
            QMessageBox.warning(self, "提示", "搜索关键词至少2个字符")
            return
        self.msg_label.setText("搜索中...")
        self.result_list.clear()
        self.add_btn.setEnabled(False)
        # 异步搜索
        self.thread = QThread()
        self.worker = SearchUserWorker(self.token, keyword)
        self.worker.moveToThread(self.thread)
        self.thread.started.connect(self.worker.run)
        self.worker.finished.connect(self.on_search_result)
        self.worker.error.connect(self.on_search_error)
        self.worker.finished.connect(self.thread.quit)
        self.worker.finished.connect(self.worker.deleteLater)
        self.thread.finished.connect(self.thread.deleteLater)
        self.thread.start()

    def on_search_result(self, users):
        """搜索结果显示"""
        self.msg_label.setText("")
        self.result_list.clear()
        if not users:
            item = QListWidgetItem("未找到相关用户")
            item.setTextAlignment(Qt.AlignCenter)
            self.result_list.addItem(item)
            print(">>> on_search_result: No users found, added placeholder item")
            return

        print(f">>> on_search_result: found {len(users)} users")
        for user in users:
            item = QListWidgetItem()
            widget = self.create_user_item(user)
            item.setSizeHint(QSize(0, max(56, widget.sizeHint().height())))
            item.setData(Qt.UserRole, user)
            self.result_list.addItem(item)
            self.result_list.setItemWidget(item, widget)

    def on_search_error(self, msg):
        self.msg_label.setText(f"搜索失败: {msg}")

    def create_user_item(self, user):
        """创建用户列表项（显示头像/昵称/邮箱/好友状态）"""
        print(f"    Creating item for user: {user}")
        widget = QWidget()
        layout = QGridLayout(widget)
        layout.setContentsMargins(14, 12, 14, 12)
        layout.setHorizontalSpacing(12)
        layout.setVerticalSpacing(2)
        widget.setMinimumHeight(72)
        # 头像（首字母）
        avatar = QLabel()
        avatar.setFixedSize(40, 40)
        avatar.setStyleSheet("border-radius: 18px; background-color: #2196F3; color: white; font-size: 16px; qproperty-alignment: AlignCenter;")
        first_char = user['nickname'][0].upper() if user['nickname'] else "?"
        avatar.setText(first_char)
        layout.addWidget(avatar, 0, 0, 2, 1, Qt.AlignVCenter)

        # 用户信息（两行）
        name_label = QLabel(user['nickname'])
        name_label.setStyleSheet("font-weight: bold; font-size: 13px;")
        name_label.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        email_label = QLabel(user['email'])
        email_label.setStyleSheet("color: #666; font-size: 12px;")
        email_label.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        layout.addWidget(name_label, 0, 1, 1, 1)
        layout.addWidget(email_label, 1, 1, 1, 1)

        # 好友状态标签（右侧两行居中）
        status_label = QLabel()
        status_label.setFixedWidth(96)
        status_label.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
        if user.get('is_friend'):
            status_label.setText("已是好友")
            status_label.setStyleSheet("color: #4CAF50; font-size: 12px;")
        elif user.get('request_sent'):
            status_label.setText("请求已发送")
            status_label.setStyleSheet("color: #FF9800; font-size: 12px;")
        elif user.get('request_received'):
            status_label.setText("收到请求")
            status_label.setStyleSheet("color: #2196F3; font-size: 12px;")
        else:
            status_label.setText("可添加")
            status_label.setStyleSheet("color: #999; font-size: 12px;")
        layout.addWidget(status_label, 0, 2, 2, 1, Qt.AlignRight | Qt.AlignVCenter)

        layout.setColumnStretch(1, 1)
        return widget

    def on_selection_changed(self):
        """列表选择变化，判断是否可发送请求"""
        print(">>> on_selection_changed triggered")
        selected = self.result_list.selectedItems()
        print(f"    selected items count: {len(selected)}")

        if not selected:
            self.add_btn.setEnabled(False)
            self.selected_user = None
            print("    No selection, set selected_user to None")
            return

        self.selected_user = selected[0].data(Qt.UserRole)
        print(f"    selected_user data: {self.selected_user}, type: {type(self.selected_user)}")

        if self.selected_user is None:
            self.add_btn.setEnabled(False)
            print("    selected_user is None (placeholder item?), disabling button")
            return

        # 仅当「非好友、未发送请求、未收到请求」时启用按钮
        if (not self.selected_user.get('is_friend') and
                not self.selected_user.get('request_sent') and
                not self.selected_user.get('request_received')):
            self.add_btn.setEnabled(True)
            print("    User is addable, enabling button")
        else:
            self.add_btn.setEnabled(False)
            print("    User is not addable (already friend/request sent/received), button disabled")

    def send_request(self):
        """发送好友请求（二次确认+异步调用）"""
        if not self.selected_user:
            return
        # 二次确认
        reply = QMessageBox.question(
            self, "确认",
            f"确定向【{self.selected_user['nickname']}】发送好友请求吗？",
            QMessageBox.Yes | QMessageBox.No
        )
        if reply != QMessageBox.Yes:
            return
        # 禁用按钮，显示加载
        self.add_btn.setEnabled(False)
        self.msg_label.setText("发送中...")
        # 异步发送请求
        self.thread = QThread()
        self.worker = SendFriendRequestWorker(self.token, self.selected_user['user_id'])
        self.worker.moveToThread(self.thread)
        self.thread.started.connect(self.worker.run)
        self.worker.finished.connect(self.on_request_sent)
        self.worker.finished.connect(self.thread.quit)
        self.worker.finished.connect(self.worker.deleteLater)
        self.thread.finished.connect(self.thread.deleteLater)
        self.thread.start()

    def on_request_sent(self, success, msg):
        """处理发送请求结果"""
        self.add_btn.setEnabled(True)
        if success:
            QMessageBox.information(self, "成功", msg)
            self.request_sent.emit()  # 发送信号通知主窗口刷新
            self.close()  # 关闭弹窗
        else:
            QMessageBox.warning(self, "失败", msg)
            self.msg_label.setText(msg)
