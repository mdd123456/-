from PySide6.QtWidgets import *
from PySide6.QtCore import *
from PySide6.QtGui import *
from core.api_client import APIClient

class CreateGroupWorker(QObject):
    finished = Signal(bool, str, object)
    def __init__(self, token, name, announcement):
        super().__init__()
        self.token = token
        self.name = name
        self.announcement = announcement
    def run(self):
        from core.api_client import APIClient
        api = APIClient(self.token)
        result = api.create_group(self.name, self.announcement)
        if result.get('success'):
            self.finished.emit(True, '创建成功', result.get('data', {}))
        else:
            self.finished.emit(False, result.get('message', '创建失败'), {})

class CreateGroupDialog(QDialog):
    def __init__(self, token, parent=None):
        super().__init__(parent)
        self.token = token
        self.api = APIClient(token)
        self.setWindowTitle("创建群组")
        self.setFixedSize(400, 250)
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)

        layout.addWidget(QLabel("群名称"))
        self.name_edit = QLineEdit()
        self.name_edit.setPlaceholderText("请输入群名称")
        layout.addWidget(self.name_edit)

        layout.addWidget(QLabel("群公告（可选）"))
        self.announcement_edit = QTextEdit()
        self.announcement_edit.setMaximumHeight(80)
        self.announcement_edit.setPlaceholderText("请输入群公告...")
        layout.addWidget(self.announcement_edit)

        btn_layout = QHBoxLayout()
        self.create_btn = QPushButton("创建")
        self.create_btn.clicked.connect(self.do_create)
        btn_layout.addStretch()
        btn_layout.addWidget(self.create_btn)
        btn_layout.addWidget(QPushButton("取消", clicked=self.close))
        layout.addLayout(btn_layout)

        self.status_label = QLabel()
        self.status_label.setStyleSheet("color: #666;")
        layout.addWidget(self.status_label)

    def do_create(self):
        name = self.name_edit.text().strip()
        if not name:
            QMessageBox.warning(self, "提示", "群名称不能为空")
            return
        announcement = self.announcement_edit.toPlainText().strip()

        self.create_btn.setEnabled(False)
        self.status_label.setText("创建中...")

        self.thread = QThread()
        self.worker = CreateGroupWorker(self.token, name, announcement)
        self.worker.moveToThread(self.thread)
        self.thread.started.connect(self.worker.run)
        self.worker.finished.connect(self.on_created)
        self.worker.finished.connect(self.thread.quit)
        self.worker.finished.connect(self.worker.deleteLater)
        self.thread.finished.connect(self.thread.deleteLater)
        self.thread.start()

    def on_created(self, success, msg, data):
        self.create_btn.setEnabled(True)
        if success:
            QMessageBox.information(self, "成功", msg)
            self.accept()
        else:
            QMessageBox.warning(self, "失败", msg)
            self.status_label.setText(msg)
