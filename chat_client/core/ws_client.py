from PySide6.QtCore import QObject, Signal, QUrl
from PySide6.QtWebSockets import QWebSocket
from PySide6.QtNetwork import QAbstractSocket
import json
import time
from PySide6.QtCore import QTimer
class WebSocketClient(QObject):
    message_received = Signal(dict)   # 接收到消息
    status_changed = Signal(str)      # 连接状态变化

    def __init__(self, token,path='/ws/chat/'):
        super().__init__()
        self.token = token
        self.path = path
        self.websocket = QWebSocket()
        self.websocket.connected.connect(self.on_connected)
        self.websocket.disconnected.connect(self.on_disconnected)
        self.websocket.textMessageReceived.connect(self.on_text_message)
        self.websocket.errorOccurred.connect(self.on_error)

        self.reconnect_timer = QTimer()
        self.reconnect_timer.setSingleShot(True)
        self.reconnect_timer.timeout.connect(self.reconnect)
        self.reconnect_attempt = 0
        self.max_reconnect_attempts = 10
        self.base_reconnect_delay = 1  # 初始1秒
        self._pending_ai_messages = []


    def connect_to_server(self, *args, **kwargs):
        token = kwargs.get("token", None)
        path = kwargs.get("path", None)
        ws_origin = kwargs.get("ws_origin", None)

        if args:
            for a in args:
                if isinstance(a, str):
                    if a.startswith(("ws://", "wss://")):
                        ws_origin = a
                    elif a.startswith("/"):
                        path = a
                    elif a.count(".") >= 2 and len(a) >= 20:
                        token = a

        if token is not None:
            self.token = token
        if path is not None:
            self.path = path

        if ws_origin is None:
            from core.client_config import get_ws_origin
            ws_origin = get_ws_origin()

        url = QUrl(f"{ws_origin}{self.path}?token={self.token}")
        self.status_changed.emit('connecting')
        self.websocket.open(url)

    def connect_to_ai(self):
        self.path = '/ws/ai/'
        self.connect_to_server()

    def reconnect(self):
        """尝试重连"""
        if self.reconnect_attempt < self.max_reconnect_attempts:
            self.reconnect_attempt += 1
            self.connect_to_server()
        else:
            self.status_changed.emit('reconnect_failed')

    def disconnect(self):
        self.websocket.close()

    def send_private_message(self, receiver_id, content, encrypted_key=None, encrypted_keys=None, iv=None, client_msg_id=None):
        """
        发送加密的私聊消息
        :param receiver_id: 接收方用户ID
        :param content: 加密后的消息内容（Base64）
        :param encrypted_key: 加密的AES密钥（Base64）
        :param iv: 初始化向量（Base64）
        :param client_msg_id: 客户端消息ID（用于去重）
        """
        msg = {
            'type': 'private_message',
            'receiver_id': receiver_id,
            'content': content,
        }
        if encrypted_key:
            msg['encrypted_key'] = encrypted_key
        if encrypted_keys:
            msg['encrypted_keys'] = encrypted_keys
        if iv:
            msg['iv'] = iv
        if client_msg_id:
            msg['client_msg_id'] = client_msg_id
        self.websocket.sendTextMessage(json.dumps(msg))


    def send_group_message(self, group_id, content, encrypted_keys=None, iv=None, client_msg_id=None):
        """
        发送加密的群聊消息
        :param group_id: 群组ID
        :param content: 加密后的消息内容（Base64）
        :param encrypted_keys: 为每个成员加密的AES密钥字典 {user_id: encrypted_key}
        :param iv: 初始化向量（Base64）
        :param client_msg_id: 客户端消息ID（用于去重）
        """
        msg = {
            'type': 'group_message',
            'group_id': group_id,
            'content': content,
        }
        if encrypted_keys:
            msg['encrypted_keys'] = encrypted_keys
        if iv:
            msg['iv'] = iv
        if client_msg_id:
            msg['client_msg_id'] = client_msg_id
        self.websocket.sendTextMessage(json.dumps(msg))

    def send_ai_message(self, session_id, content):
        if not self.token:
            self.status_changed.emit('no_token')
            return False

        if self.websocket.state() != QAbstractSocket.ConnectedState:
            self._pending_ai_messages.append({
                'type': 'ai_message',
                'session_id': session_id,
                'content': content,
            })
            self.connect_to_server()
            return True

        msg = {
            'type': 'ai_message',
            'session_id': session_id,
            'content': content,
        }
        self.websocket.sendTextMessage(json.dumps(msg))
        return True

    def send_ping(self):
        self.websocket.sendTextMessage(json.dumps({'type': 'ping'}))

    def on_connected(self):
        self.reconnect_attempt = 0  # 重置重连计数
        self.status_changed.emit('connected')
        # 可以启动心跳
        # self.start_heartbeat()
        if self._pending_ai_messages and self.path == '/ws/ai/':
            pending = self._pending_ai_messages
            self._pending_ai_messages = []
            for msg in pending:
                self.websocket.sendTextMessage(json.dumps(msg))

    def on_disconnected(self):
        """连接断开，触发重连"""
        self.status_changed.emit('disconnected')
        if self.reconnect_attempt < self.max_reconnect_attempts:
            # 计算退避时间：2^(attempt-1) 秒，最大30秒
            delay = min(2 ** (self.reconnect_attempt - 1), 30)
            self.reconnect_timer.start(int(delay * 1000))
        else:
            self.status_changed.emit('reconnect_failed')

    def on_text_message(self, message):
        try:
            data = json.loads(message)
            self.message_received.emit(data)
        except Exception as e:
            print(f"解析消息失败: {e}")

    def on_error(self, error):
        print(f"WebSocket 错误: {error}")
        #self.status_changed.emit('error')
        # 如果连接已断开，error 也会触发 disconnected，所以这里不做特殊处理


class WSClient(QObject):
    connected = Signal()
    disconnected = Signal()
    message_received = Signal(object)   # 收到消息
    error_occurred = Signal(str)

    def __init__(self, token=None):
        super().__init__()
        self.token = token
        self.socket = QWebSocket()
        self.socket.connected.connect(self._on_connected)
        self.socket.disconnected.connect(self._on_disconnected)
        self.socket.textMessageReceived.connect(self._on_text_message)
        self.socket.errorOccurred.connect(self._on_error)

    def connect_to_server(self, url=None):
        if not url:
            from core.client_config import get_ws_origin
            url = get_ws_origin() + "/ws/chat/"
        if self.token:
            full_url = f"{url}?token={self.token}"
            self.socket.open(QUrl(full_url))
        else:
            self.error_occurred.emit("No token provided")



    def send_message(self, data):
        """发送 JSON 消息"""
        if self.socket.state() == QAbstractSocket.ConnectedState:
            self.socket.sendTextMessage(json.dumps(data, ensure_ascii=False))
        else:
            self.error_occurred.emit("WebSocket not connected")

    def _on_connected(self):
        self.connected.emit()

    def _on_disconnected(self):
        self.disconnected.emit()

    def _on_text_message(self, message):
        try:
            data = json.loads(message)
            self.message_received.emit(data)
        except json.JSONDecodeError:
            pass

    def _on_error(self, error):
        self.error_occurred.emit(self.socket.errorString())

    def disconnect(self):
        self.socket.close()
