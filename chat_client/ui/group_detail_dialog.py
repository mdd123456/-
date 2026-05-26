from PySide6.QtWidgets import *
from PySide6.QtCore import *
from PySide6.QtGui import *
from core.api_client import APIClient
from ui.main_window import LoadGroupMembersWorker
from ui.widgets.member_item import MemberItemWidget


class GroupDetailDialog(QDialog):
    def __init__(self, token, group_data, parent=None):
        super().__init__(parent)
        self.token = token
        self.group_data = group_data  # 包含 id, name, announcement, role 等
        self.group_id = group_data['id']
        self.api = APIClient(token)
        self.members = []  # 存储成员列表
        self._active_threads = []  # 跟踪所有活动的线程，防止被GC以及在关闭时安全退出
        self.setWindowTitle(f"群组详情 - {group_data['name']}")
        self.setFixedSize(400, 500)
        self.setup_ui()
        self.load_members()

    def setup_ui(self):
        layout = QVBoxLayout(self)

        # 群名称和公告显示
        info_widget = QWidget()
        info_layout = QFormLayout(info_widget)
        self.name_label = QLabel(self.group_data['name'])
        self.announcement_label = QLabel(self.group_data.get('announcement', '无'))
        info_layout.addRow("群名称:", self.name_label)
        info_layout.addRow("公告:", self.announcement_label)

        # 如果是群主或管理员，显示“编辑”按钮
        role = self.group_data.get('role')
        if role in ['owner', 'admin']:
            edit_btn = QPushButton("编辑群信息")
            edit_btn.clicked.connect(self.edit_group_info)
            info_layout.addRow(edit_btn)

        layout.addWidget(info_widget)

        # 成员列表标题
        title_layout = QHBoxLayout()
        title_layout.addWidget(QLabel("成员列表"))
        if role in ['owner', 'admin']:
            add_member_btn = QPushButton("添加成员")
            add_member_btn.clicked.connect(self.add_member)
            title_layout.addWidget(add_member_btn)
        title_layout.addStretch()
        layout.addLayout(title_layout)

        # 成员列表
        self.member_list = QListWidget()
        self.member_list.setStyleSheet("QListWidget::item { padding: 5px; }")
        layout.addWidget(self.member_list)

        # 关闭按钮
        close_btn = QPushButton("关闭")
        close_btn.clicked.connect(self.accept)
        layout.addWidget(close_btn)

    def on_group_updated_from_ws(self, updated_group_id):
        if str(updated_group_id) == str(self.group_id):
            self.load_members()

    def load_members(self):
        # 异步加载成员列表
        thread = QThread()
        worker = LoadGroupMembersWorker(self.token, self.group_id)
        worker.moveToThread(thread)
        thread.worker = worker  # 保持对 worker 的引用，防止被垃圾回收
        
        # 建立信号连接
        thread.started.connect(worker.run)
        worker.finished.connect(self.on_members_loaded)
        worker.finished.connect(thread.quit)
        worker.finished.connect(worker.deleteLater)
        thread.finished.connect(thread.deleteLater)
        
        # 跟踪线程
        self._active_threads.append(thread)
        thread.finished.connect(lambda t=thread: self._active_threads.remove(t) if t in self._active_threads else None)
        
        thread.start()

    def closeEvent(self, event):
        # 确保所有活动的线程都安全退出
        for thread in list(self._active_threads):
            if thread.isRunning():
                thread.quit()
                thread.wait()
        self._active_threads.clear()
        super().closeEvent(event)

    def on_members_loaded(self, members, my_role, group_data):
        if group_data:
            self.group_data = group_data
            self.name_label.setText(group_data.get('name', ''))
            self.announcement_label.setText(group_data.get('announcement', '无'))
            
        self.members = members
        self.my_role = my_role
        self.member_list.clear()
        
        # 从父窗口获取当前用户 ID
        current_user_id = getattr(self.parent(), 'user_id', None)
        
        for member in members:
            item = QListWidgetItem()
            widget = MemberItemWidget(member, my_role, self.group_id, self.token, current_user_id)
            # 连接移除信号
            widget.remove_requested.connect(self.remove_member)
            item.setSizeHint(widget.sizeHint())
            item.setData(Qt.UserRole, member)
            self.member_list.addItem(item)
            self.member_list.setItemWidget(item, widget)

    def add_member(self):
        from ui.dialogs.select_friend_dialog import SelectFriendDialog
        dialog = SelectFriendDialog(self.token, self)
        if dialog.exec() == QDialog.Accepted:
            selected_friend_id = dialog.selected_friend_id
            if selected_friend_id:
                self.add_member_api(selected_friend_id)

    def add_member_api(self, friend_id):
        # 异步调用添加成员
        thread = QThread()
        worker = AddGroupMemberWorker(self.token, self.group_id, friend_id)
        worker.moveToThread(thread)
        thread.worker = worker  # 防止被垃圾回收
        
        thread.started.connect(worker.run)
        worker.finished.connect(self.on_member_added)
        worker.finished.connect(thread.quit)
        worker.finished.connect(worker.deleteLater)
        thread.finished.connect(thread.deleteLater)
        
        self._active_threads.append(thread)
        thread.finished.connect(lambda t=thread: self._active_threads.remove(t) if t in self._active_threads else None)
        
        thread.start()

    def on_member_added(self, success, message):
        if success:
            QMessageBox.information(self, "成功", "成员已添加")
            self.load_members()  # 刷新成员列表
        else:
            QMessageBox.warning(self, "失败", message)

    def remove_member(self, group_id, user_id):
        thread = QThread()
        worker = RemoveGroupMemberWorker(self.token, group_id, user_id)
        worker.moveToThread(thread)
        thread.worker = worker  # 防止被垃圾回收
        
        thread.started.connect(worker.run)
        worker.finished.connect(self.on_member_removed)
        worker.finished.connect(thread.quit)
        worker.finished.connect(worker.deleteLater)
        thread.finished.connect(thread.deleteLater)
        
        self._active_threads.append(thread)
        thread.finished.connect(lambda t=thread: self._active_threads.remove(t) if t in self._active_threads else None)
        
        thread.start()

    def on_member_removed(self, success, message):
        if success:
            QMessageBox.information(self, "成功", "成员已移除")
            self.load_members()
        else:
            QMessageBox.warning(self, "失败", message)

    def edit_group_info(self):
        dialog = QDialog(self)
        dialog.setWindowTitle("编辑群信息")
        layout = QFormLayout(dialog)

        name_edit = QLineEdit(self.group_data['name'])
        announcement_edit = QTextEdit()
        announcement_edit.setPlainText(self.group_data.get('announcement', ''))
        layout.addRow("群名称:", name_edit)
        layout.addRow("群公告:", announcement_edit)

        btn_box = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        btn_box.accepted.connect(dialog.accept)
        btn_box.rejected.connect(dialog.reject)
        layout.addRow(btn_box)

        if dialog.exec() == QDialog.Accepted:
            new_name = name_edit.text().strip()
            new_announcement = announcement_edit.toPlainText().strip()
            self.update_group_info(new_name, new_announcement)

    def update_group_info(self, name, announcement):
        thread = QThread()
        worker = UpdateGroupWorker(self.token, self.group_id, name, announcement)
        worker.moveToThread(thread)
        thread.worker = worker  # 防止被垃圾回收
        
        thread.started.connect(worker.run)
        worker.finished.connect(self.on_group_info_updated)
        worker.finished.connect(thread.quit)
        worker.finished.connect(worker.deleteLater)
        thread.finished.connect(thread.deleteLater)
        
        self._active_threads.append(thread)
        thread.finished.connect(lambda t=thread: self._active_threads.remove(t) if t in self._active_threads else None)
        
        thread.start()

    def on_group_info_updated(self, success, message):
        if success:
            QMessageBox.information(self, "成功", "群信息已更新")
            self.load_members()
        else:
            QMessageBox.warning(self, "失败", message)


class AddGroupMemberWorker(QObject):
    finished = Signal(bool, str)
    def __init__(self, token, group_id, user_id):
        super().__init__()
        self.token = token
        self.group_id = group_id
        self.user_id = user_id
    def run(self):
        api = APIClient(self.token)
        result = api.add_member(self.group_id, self.user_id)
        if result.get('success'):
            self.finished.emit(True, result.get('message', '添加成功'))
        else:
            self.finished.emit(False, result.get('message', '添加失败'))

class RemoveGroupMemberWorker(QObject):
    finished = Signal(bool, str)
    def __init__(self, token, group_id, user_id):
        super().__init__()
        self.token = token
        self.group_id = group_id
        self.user_id = user_id
    def run(self):
        api = APIClient(self.token)
        result = api.remove_member(self.group_id, self.user_id)
        if result.get('success'):
            self.finished.emit(True, result.get('message', '移除成功'))
        else:
            self.finished.emit(False, result.get('message', '移除失败'))

class UpdateGroupWorker(QObject):
    finished = Signal(bool, str)
    def __init__(self, token, group_id, name, announcement):
        super().__init__()
        self.token = token
        self.group_id = group_id
        self.name = name
        self.announcement = announcement
    def run(self):
        api = APIClient(self.token)
        data = {}
        if self.name:
            data['name'] = self.name
        if self.announcement:
            data['announcement'] = self.announcement
        result = api.update_group(self.group_id, data)
        if result.get('success'):
            self.finished.emit(True, result.get('message', '更新成功'))
        else:
            self.finished.emit(False, result.get('message', '更新失败'))