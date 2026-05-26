import re  # 用于邮箱校验

from PySide6.QtCore import *
from PySide6.QtGui import *
from PySide6.QtWidgets import *

from core.api_client import APIClient
from core.cache import Cache
from core.crypto import generate_rsa_keypair

from core.crypto import encrypt_password

class GetPublicKeyWorker(QObject):
    finished = Signal(str)
    def __init__(self):
        super().__init__()
    def run(self):
        try:
            from core.api_client import APIClient
            api = APIClient()
            result = api.get_server_public_key()
            if result.get('success'):
                public_key = result.get('data', {}).get('public_key') or result.get('public_key')
                self.finished.emit(public_key or '')
            else:
                self.finished.emit('')
        except Exception as e:
            self.finished.emit('')

class LoginWindow(QWidget):
    login_success = Signal(object)

    def __init__(self, cache):
        super().__init__()
        self.cache = cache
        self.api = APIClient()
        self._login_password = None  # 新增：临时存储登录密码
        self._login_email = None
        self._login_in_progress = False
        self.setup_ui()
        self.check_saved_login()

    def setup_ui(self):
        self.setWindowTitle("Chat System 登录")
        self.setFixedSize(400, 500)

        layout = QVBoxLayout()
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(15)

        # 标题
        title = QLabel("Chat System")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 24px; font-weight: bold; color: #2196F3;")

        # 邮箱
        self.email_edit = QLineEdit()
        self.email_edit.setPlaceholderText("邮箱")

        # 密码
        self.password_edit = QLineEdit()
        self.password_edit.setPlaceholderText("密码")
        self.password_edit.setEchoMode(QLineEdit.Password)

        # 登录按钮
        self.login_btn = QPushButton("登录")
        self.login_btn.clicked.connect(self.do_login)

        # 消息标签
        self.msg_label = QLabel()
        self.msg_label.setStyleSheet("color: red;")

        # 链接布局
        link_layout = QHBoxLayout()
        self.register_link = QPushButton("注册")
        self.register_link.setFlat(True)
        self.register_link.clicked.connect(self.show_register)
        self.forget_link = QPushButton("忘记密码")
        self.forget_link.setFlat(True)
        self.forget_link.clicked.connect(self.show_forget)
        link_layout.addWidget(self.register_link)
        link_layout.addStretch()
        link_layout.addWidget(self.forget_link)

        layout.addWidget(title)
        layout.addWidget(self.email_edit)
        layout.addWidget(self.password_edit)
        layout.addWidget(self.login_btn)
        layout.addWidget(self.msg_label)
        layout.addLayout(link_layout)
        layout.addStretch()

        self.setLayout(layout)

    def check_saved_login(self):
        """改为填充最近登录的邮箱，不自动登录"""
        last_email = self.cache.get_last_user()
        if last_email:
            self.email_edit.setText(last_email)
            self.password_edit.setFocus()  # 将焦点移到密码框
        # 移除原有的自动登录逻辑（不再验证token自动登录）

    def do_login(self):
        if self._login_in_progress:
            self.msg_label.setText("登录中，请稍候...")
            return

        email = self.email_edit.text().strip()
        password = self.password_edit.text().strip()
        if not email or not password:
            self.msg_label.setText("请填写邮箱和密码")
            return

        self._login_email = email
        self._login_password = password
        self._login_in_progress = True

        self.login_btn.setEnabled(False)
        self.login_btn.setText("获取密钥中...")

        self.cleanup_old_threads()  # 可选

        self.get_key_thread = QThread()
        self.get_key_worker = GetPublicKeyWorker()
        self.get_key_worker.moveToThread(self.get_key_thread)
        self.get_key_thread.started.connect(self.get_key_worker.run)
        # ✅ 修改点：lambda 只传递一个参数
        self.get_key_worker.finished.connect(lambda pk: self.on_public_key_got(pk))
        self.get_key_worker.finished.connect(self.get_key_thread.quit)
        self.get_key_worker.finished.connect(self.get_key_worker.deleteLater)
        self.get_key_thread.finished.connect(self.get_key_thread.deleteLater)
        self.get_key_thread.start()

    def cleanup_old_threads(self):
        """停止并清理可能正在运行的旧线程"""
        for attr in ['get_key_thread', 'login_thread']:
            thread = getattr(self, attr, None)
            if thread and thread.isRunning():
                thread.quit()
                if not thread.wait(2000):  # 等待最多2秒
                    thread.terminate()
                    thread.wait()
                # 删除线程引用，让垃圾回收处理
                setattr(self, attr, None)

    def on_public_key_got(self, public_key):
        try:
            if not public_key:
                self.msg_label.setText("获取加密密钥失败")
                self.login_btn.setEnabled(True)
                self.login_btn.setText("登录")
                self._login_password = None
                self._login_in_progress = False
                return

            encrypted_password = encrypt_password(self._login_password, public_key)
            self.login_btn.setText("登录中...")

            self.login_thread = QThread()
            self.login_worker = LoginWorker(self._login_email, encrypted_password)
            self.login_worker.moveToThread(self.login_thread)
            self.login_thread.started.connect(self.login_worker.run)
            self.login_worker.finished.connect(self.on_login_result)
            self.login_worker.finished.connect(self.login_thread.quit)
            self.login_worker.finished.connect(self.login_worker.deleteLater)
            self.login_thread.finished.connect(self.login_thread.deleteLater)
            self.login_thread.start()
        except Exception as e:
            self.msg_label.setText(f"加密失败: {e}")
            self.login_btn.setEnabled(True)
            self.login_btn.setText("登录")
            self._login_password = None
            self._login_in_progress = False
    def on_login_result(self, success, data, message):
        try:
            self.login_btn.setEnabled(True)
            self.login_btn.setText("登录")
            if success:
                if 'access' not in data or 'user' not in data:
                    self.msg_label.setText("登录失败：缺少Token/用户信息")
                    return

                email = data['user'].get('email') or self.email_edit.text().strip()
                # 使用保存的临时密码解密私钥
                private_key = self.load_private_key(email, self._login_password)
                if private_key is None:
                    self.msg_label.setText("无法加载私钥，请检查密码或重新注册")
                    self._login_password = None
                    return

                # 保存用户数据到缓存
                self.cache.save_user_data(
                    email=email,
                    token=data['access'],
                    refresh=data.get('refresh', ''),
                    user_info_dict=data['user'],
                    encrypted_private_key=None  # 加密私钥已在用户组中，无需再存
                )
                # 将私钥存入内存，供主窗口使用
                self.cache.save_current_private_key(private_key)
                # 记录最后登录用户
                self.cache.set_last_user(email)

                # 清除临时密码
                self._login_password = None

                # 发射信号并关闭
                self.login_success.emit(data)
                self.close()
                self._login_password = None
            else:
                self.msg_label.setText(message)
                self._login_password = None  # 登录失败也清除密码
        except Exception as e:
            import traceback
            traceback.print_exc()
            self.msg_label.setText(f"内部错误: {e}")
        finally:
            self.login_btn.setEnabled(True)
            self.login_btn.setText("登录")
            self._login_password = None
            self._login_in_progress = False  # 重置标志



    def show_register(self):
        try:
            if getattr(self, "_register_dialog", None) is None:
                self._register_dialog = RegisterDialog(self)
                self._register_dialog.setWindowModality(Qt.ApplicationModal)
                self._register_dialog.finished.connect(lambda *_: setattr(self, "_register_dialog", None))
            self._register_dialog.show()
            self._register_dialog.activateWindow()
            self._register_dialog.raise_()
        except Exception as e:
            import traceback
            traceback.print_exc()
            QMessageBox.critical(self, "错误", f"打开注册界面失败：{e}")

    def show_forget(self):
        try:
            if getattr(self, "_forget_dialog", None) is None:
                self._forget_dialog = ForgetPasswordDialog(self)
                self._forget_dialog.setWindowModality(Qt.ApplicationModal)
                self._forget_dialog.finished.connect(lambda *_: setattr(self, "_forget_dialog", None))
            self._forget_dialog.show()
            self._forget_dialog.activateWindow()
            self._forget_dialog.raise_()
        except Exception as e:
            import traceback
            traceback.print_exc()
            QMessageBox.critical(self, "错误", f"打开找回密码界面失败：{e}")

    def load_private_key(self, email, password):
        """从缓存加载并解密私钥，返回私钥字符串"""
        encrypted = self.cache.get_encrypted_private_key(email)
        if not encrypted:
            return None
        try:
            from core.crypto import decrypt_private_key_with_password
            private_key = decrypt_private_key_with_password(encrypted, password)
            return private_key
        except Exception as e:
            print(f"解密私钥失败: {e}")
            return None



class LoginWorker(QObject):
    finished = Signal(bool, object, str)
    def __init__(self, email, encrypted_password):
        super().__init__()
        self.email = email
        self.encrypted_password = encrypted_password

    def run(self):
        try:
            from core.api_client import APIClient
            api = APIClient()
            result = api.login(self.email, encrypted_password=self.encrypted_password)
            self.finished.emit(result.get('success', False), result.get('data', {}), result.get('message', ''))
        except Exception as e:
            import traceback
            traceback.print_exc()  # 打印完整堆栈
            self.finished.emit(False, {}, f"登录异常: {str(e)}")







class RegisterDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.api = APIClient()
        self.cache = Cache()
        self.encrypted_private_key = None
        self.timer = QTimer()
        self.countdown = 60
        self.setup_ui()
        #self.load_saved_users()  # 新增
        #self.check_saved_login()
        self.setWindowTitle("注册")
        self.setFixedSize(350, 400)

    def load_saved_users(self):
        """从缓存加载已保存用户邮箱，填充下拉框"""
        users = self.cache.get_user_list()
        self.user_combo.clear()
        self.user_combo.addItem("选择已有账号...", None)
        for email in users:
            data = self.cache.get_user_data(email)
            if data and data['user_info']:
                nickname = data['user_info'].get('nickname', '')
                display = f"{nickname} ({email})"
                self.user_combo.addItem(display, email)  # 存储邮箱作为数据


    def setup_ui(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)

        self.email_edit = QLineEdit()
        self.email_edit.setPlaceholderText("邮箱")

        self.nickname_edit = QLineEdit()
        self.nickname_edit.setPlaceholderText("昵称")

        self.password_edit = QLineEdit()
        self.password_edit.setPlaceholderText("密码")
        self.password_edit.setEchoMode(QLineEdit.Password)

        self.code_edit = QLineEdit()
        self.code_edit.setPlaceholderText("验证码")

        self.send_code_btn = QPushButton("发送验证码")
        self.send_code_btn.clicked.connect(self.send_code)

        self.register_btn = QPushButton("注册")
        self.register_btn.clicked.connect(self.do_register)

        self.msg_label = QLabel()
        self.msg_label.setStyleSheet("color: red;")

        self.user_combo = QComboBox()
        self.user_combo.addItem("选择已有账号...", None)
        self.user_combo.currentIndexChanged.connect(self.on_user_selected)

        code_layout = QHBoxLayout()
        code_layout.addWidget(self.code_edit)
        code_layout.addWidget(self.send_code_btn)

        layout.addWidget(self.user_combo)
        layout.addWidget(QLabel("邮箱"))
        layout.addWidget(self.email_edit)
        layout.addWidget(QLabel("昵称"))
        layout.addWidget(self.nickname_edit)
        layout.addWidget(QLabel("密码"))
        layout.addWidget(self.password_edit)
        layout.addWidget(QLabel("验证码"))
        layout.addLayout(code_layout)
        layout.addWidget(self.register_btn)
        layout.addWidget(self.msg_label)

        self.setLayout(layout)

    def on_user_selected(self, index):
        """当用户从下拉框选择时，自动填充邮箱"""
        email = self.user_combo.itemData(index)
        if email:
            self.email_edit.setText(email)
            if hasattr(self, "password_edit"):
                self.password_edit.setFocus()

    def validate_email(self, email):
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None

    def send_code(self):
        email = self.email_edit.text().strip()
        if not email:
            self.msg_label.setText("请输入邮箱")
            return
        if not self.validate_email(email):
            self.msg_label.setText("请输入有效的邮箱格式")
            return

        self.send_code_btn.setEnabled(False)
        self.send_code_btn.setText("发送中...")
        self.timer.stop()
        try:
            self.timer.timeout.disconnect()
        except (TypeError, RuntimeError):
            pass
        self.countdown = 60

        self.send_code_thread = QThread()
        self.send_code_worker = SendCodeWorker(email, 'register')
        self.send_code_worker.moveToThread(self.send_code_thread)
        self.send_code_thread.worker = self.send_code_worker
        self.send_code_thread.started.connect(self.send_code_worker.run)
        self.send_code_worker.finished.connect(self.on_send_code_result)
        self.send_code_worker.finished.connect(self.send_code_thread.quit)
        self.send_code_worker.finished.connect(self.send_code_worker.deleteLater)
        self.send_code_thread.finished.connect(self.send_code_thread.deleteLater)
        self.send_code_thread.start()

    def update_countdown(self):
        self.countdown -= 1
        if self.countdown <= 0:
            self.timer.stop()
            self.countdown = 60
            self.send_code_btn.setEnabled(True)
            self.send_code_btn.setText("发送验证码")
        else:
            self.send_code_btn.setText(f"重新发送({self.countdown}s)")

    def on_send_code_result(self, success, message, debug_code=""):
        if success:
            self.msg_label.setText("验证码已发送（请注意查收）")
            if debug_code:
                QMessageBox.information(self, "提示", f"调试验证码: {debug_code}")
            self.timer.timeout.connect(self.update_countdown)
            self.timer.start(1000)
        else:
            self.msg_label.setText(message or "验证码发送失败")
            self.send_code_btn.setEnabled(True)
            self.send_code_btn.setText("发送验证码")
            self.timer.stop()
            self.countdown = 60

    def do_register(self):
        email = self.email_edit.text().strip()
        nickname = self.nickname_edit.text().strip()
        password = self.password_edit.text().strip()
        code = self.code_edit.text().strip()

        if not all([email, nickname, password, code]):
            self.msg_label.setText("请填写完整信息")
            return

        if len(password) < 6:
            self.msg_label.setText("密码至少6位")
            return
        try:
            private_pem, public_pem = generate_rsa_keypair()
        except Exception as e:
            self.msg_label.setText(f"密钥生成失败: {str(e)}")
            return

        try:
            from core.crypto import encrypt_private_key_with_password
            self.encrypted_private_key = encrypt_private_key_with_password(private_pem, password)
        except Exception as e:
            self.msg_label.setText(f"私钥加密失败: {str(e)}")
            return

            # 调用注册API，带上公钥
        self.register_btn.setEnabled(False)
        self.msg_label.setText("注册中...")

        # 使用线程调用API
        self.thread = QThread()
        self.worker = RegisterWorker(email, nickname, password, code, public_pem)
        self.worker.moveToThread(self.thread)
        self.thread.started.connect(self.worker.run)
        self.worker.finished.connect(self.on_register_result)
        self.worker.finished.connect(self.thread.quit)
        self.worker.finished.connect(self.worker.deleteLater)
        self.thread.finished.connect(self.thread.deleteLater)
        self.thread.start()
    def on_register_result(self, success, message, data):
        self.register_btn.setEnabled(True)
        if success:
            user_id = data['user']['id']
            email = data['user']['email']

            # 将加密私钥存入 Cache 的用户组（基于邮箱）
            if self.encrypted_private_key:
                self.cache.save_user_data(
                    email=email,
                    token=None,                 # 注册后无 token
                    refresh=None,
                    user_info_dict=data['user'],
                    encrypted_private_key=self.encrypted_private_key
                )
                # 清除暂存
                self.encrypted_private_key = None

            QMessageBox.information(self, "成功", "注册成功，请登录")
            self.accept()
        else:
            self.msg_label.setText(message)
            # 注册失败，清除暂存私钥（可选）
            self.encrypted_private_key = None
            
class ForgetPasswordDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.api = APIClient()
        self.setWindowTitle("找回密码")
        self.setFixedSize(350, 300)
        self.timer = QTimer()  # 验证码倒计时定时器
        self.countdown = 60  # 倒计时60秒
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)

        self.email_edit = QLineEdit()
        self.email_edit.setPlaceholderText("邮箱")

        self.code_edit = QLineEdit()
        self.code_edit.setPlaceholderText("验证码")

        self.new_password_edit = QLineEdit()
        self.new_password_edit.setPlaceholderText("新密码（至少6位）")
        self.new_password_edit.setEchoMode(QLineEdit.Password)

        self.send_code_btn = QPushButton("发送验证码")
        self.send_code_btn.clicked.connect(self.send_code)

        self.reset_btn = QPushButton("重置密码")
        self.reset_btn.clicked.connect(self.do_reset)

        self.msg_label = QLabel()
        self.msg_label.setStyleSheet("color: red;")

        code_layout = QHBoxLayout()
        code_layout.addWidget(self.code_edit)
        code_layout.addWidget(self.send_code_btn)

        layout.addWidget(QLabel("邮箱"))
        layout.addWidget(self.email_edit)
        layout.addWidget(QLabel("验证码"))
        layout.addLayout(code_layout)
        layout.addWidget(QLabel("新密码"))
        layout.addWidget(self.new_password_edit)
        layout.addWidget(self.reset_btn)
        layout.addWidget(self.msg_label)

        self.setLayout(layout)
        self.send_code_btn.clicked.connect(self.send_code)

    def validate_email(self, email):
        """校验邮箱格式"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None

    def send_code(self):
        """异步发送验证码（带倒计时）"""
        email = self.email_edit.text().strip()
        if not email:
            self.msg_label.setText("请输入邮箱")
            return
        if not self.validate_email(email):
            self.msg_label.setText("请输入有效的邮箱格式")
            return

        # 禁用按钮并启动倒计时
        self.send_code_btn.setEnabled(False)
        self.send_code_btn.setText("发送中...")
        self.timer.stop()
        # 断开所有之前的连接，避免重复累加
        try:
            self.timer.timeout.disconnect()
        except TypeError:
            pass  # 没有连接时忽略

        # 异步发送验证码
        self.thread = QThread()
        self.worker = SendCodeWorker(email, 'reset_password')
        self.worker.moveToThread(self.thread)
        self.thread.started.connect(self.worker.run)
        self.worker.finished.connect(self.on_send_code_result)
        self.worker.finished.connect(self.thread.quit)
        self.worker.finished.connect(self.worker.deleteLater)
        self.thread.finished.connect(self.thread.deleteLater)
        self.thread.start()



    def update_countdown(self):
        """更新验证码倒计时"""
        self.countdown -= 1
        if self.countdown <= 0:
            self.timer.stop()
            self.countdown = 60
            self.send_code_btn.setEnabled(True)
            self.send_code_btn.setText("发送验证码")
        else:
            self.send_code_btn.setText(f"重新发送({self.countdown}s)")

    def on_send_code_result(self, success, message, debug_code=""):
        """验证码发送结果处理"""
        if success:
            self.msg_label.setText("验证码已发送（请注意查收）")
            if debug_code:  # 调试模式显示验证码
                QMessageBox.information(self, "提示", f"调试验证码: {debug_code}")

            # 启动倒计时定时器（确保只连接一次）
            self.timer.timeout.connect(self.update_countdown)
            self.timer.start(1000)
        else:
            self.msg_label.setText(message or "验证码发送失败")
            # 发送失败，立即恢复按钮
            self.send_code_btn.setEnabled(True)
            self.send_code_btn.setText("发送验证码")
            # 确保停止并重置倒计时
            self.timer.stop()
            self.countdown = 60

    def do_reset(self):
        """异步重置密码"""
        email = self.email_edit.text().strip()
        code = self.code_edit.text().strip()
        new_password = self.new_password_edit.text().strip()

        # 输入校验
        if not all([email, code, new_password]):
            self.msg_label.setText("请填写完整信息")
            return
        if not self.validate_email(email):
            self.msg_label.setText("请输入有效的邮箱格式")
            return
        if len(new_password) < 6:
            self.msg_label.setText("密码长度至少6位")
            return

        # 禁用按钮，显示加载状态
        self.reset_btn.setEnabled(False)
        self.reset_btn.setText("重置中...")

        # 异步调用重置密码接口
        self.thread = QThread()
        self.worker = ResetPasswordWorker(email, code, new_password)
        self.worker.moveToThread(self.thread)
        self.thread.started.connect(self.worker.run)
        self.worker.finished.connect(self.on_reset_result)
        self.worker.finished.connect(self.thread.quit)
        self.worker.finished.connect(self.worker.deleteLater)
        self.thread.finished.connect(self.thread.deleteLater)
        self.thread.start()

    def on_reset_result(self, success, message, encrypted_private_key=""):
        """重置密码结果处理"""
        self.reset_btn.setEnabled(True)
        self.reset_btn.setText("重置密码")
        if success:
            email = self.email_edit.text().strip()
            if encrypted_private_key and email:
                cache = Cache()
                cache.save_user_data(
                    email=email,
                    token=None,
                    refresh=None,
                    user_info_dict={'email': email},
                    encrypted_private_key=encrypted_private_key
                )
            QMessageBox.information(self, "成功", "密码重置成功，请使用新密码登录")
            self.accept()
        else:
            self.msg_label.setText(message or "密码重置失败")


# 验证码发送工作线程
class SendCodeWorker(QObject):
    finished = Signal(bool, str, str)
    def __init__(self, email, code_type):
        super().__init__()
        self.email = email
        self.code_type = code_type

    def run(self):
        try:
            from core.api_client import APIClient
            api = APIClient()
            result = api.send_code(self.email, self.code_type)
            if result.get('success'):
                debug_code = ""
                data = result.get('data')
                if isinstance(data, dict):
                    debug_code = data.get('debug_code', '')
                else:
                    debug_code = result.get('debug_code', '')
                self.finished.emit(True, "", debug_code)
            else:
                self.finished.emit(False, result.get('message', '发送失败'), "")
        except Exception as e:
            self.finished.emit(False, f"网络错误: {str(e)}", "")

# 重置密码工作线程
class ResetPasswordWorker(QObject):
    finished = Signal(bool, str, str)
    def __init__(self, email, code, new_password):
        super().__init__()
        self.email = email
        self.code = code
        self.new_password = new_password
    def run(self):
        try:
            private_pem, public_pem = generate_rsa_keypair()
            from core.crypto import encrypt_private_key_with_password
            encrypted_private_key = encrypt_private_key_with_password(private_pem, self.new_password)

            from core.api_client import APIClient
            api = APIClient()
            result = api.reset_password(self.email, self.code, self.new_password, public_key=public_pem)
            if result.get('success'):
                self.finished.emit(True, "", encrypted_private_key)
            else:
                self.finished.emit(False, result.get('message', '重置失败'), "")
        except Exception as e:
            self.finished.emit(False, f"重置异常: {str(e)}", "")


class RegisterWorker(QObject):
    finished = Signal(bool, str, object)

    def __init__(self, email, nickname, password, code, public_key):
        super().__init__()
        self.email = email
        self.nickname = nickname
        self.password = password
        self.code = code
        self.public_key = public_key

    def run(self):
        # 在子线程中创建独立的 APIClient 实例
        from core.api_client import APIClient
        api = APIClient()  # 注册不需要 token
        result = api.register(self.email, self.nickname, self.password, self.code, self.public_key)
        if result.get('success'):
            self.finished.emit(True, result.get('message', ''), result.get('data', {}))
        else:
            self.finished.emit(False, result.get('message', '注册失败'), {})
