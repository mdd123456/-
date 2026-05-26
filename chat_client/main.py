import sys
from PySide6.QtWidgets import QApplication
from ui.login_window import LoginWindow
from ui.main_window import MainWindow  # 后面实现
from core.cache import Cache  # 导入 Cache
class ChatApplication:
    def __init__(self):
        self.app = QApplication(sys.argv)
        self.app.setApplicationName("Chat System")
        self.cache = Cache()
        self.login_window = None
        self.main_window = None

    def run(self):
        self.show_login()
        sys.exit(self.app.exec())

    def show_login(self):
        self.login_window = LoginWindow(self.cache)  # 传入 cache
        self.login_window.login_success.connect(self.on_login_success)
        self.login_window.show()

    def on_login_success(self, login_data):
        try:
            self.login_window.close()
            # 正确：仅传入login_data（self是MainWindow内部的默认参数，无需传）
            self.main_window = MainWindow(login_data, self.cache)
            self.main_window.show()
            self.main_window.activateWindow()
            self.main_window.raise_()
        except Exception as e:
            print(f"主窗口初始化失败：{str(e)}")
            from PySide6.QtWidgets import QMessageBox
            QMessageBox.critical(None, "错误", f"主窗口打开失败：{str(e)}")

if __name__ == "__main__":
    app = ChatApplication()
    app.run()