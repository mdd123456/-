from PySide6.QtCore import QSettings
import json
class Cache:
    def __init__(self):
        self.settings = QSettings("ChatSystem", "client")
        self._current_email = None  # 当前登录用户的邮箱，用于兼容旧方法（可选）

    def get_user_list(self):
        """
        获取所有已保存用户的邮箱列表。
        遍历所有组名，提取以 "user_" 开头的组，返回邮箱列表。
        """
        groups = self.settings.childGroups()
        users = []
        for group in groups:
            if group.startswith("user_"):
                email = group[5:]  # 去掉 "user_" 前缀
                users.append(email)
        return users

    def _user_group(self, email):
        """返回用户组名（使用邮箱）"""
        return f"user_{email}"

    def save_user_data(self, email, token, refresh, user_info_dict, encrypted_private_key):
        """
        保存用户所有数据到对应的组。
        :param email: 用户邮箱（作为组标识）
        :param token: access_token
        :param refresh: refresh_token
        :param user_info_dict: 用户信息字典，如 {'id':..., 'nickname':..., 'email':...}
        :param encrypted_private_key: 加密后的私钥（字符串）
        """
        self.settings.beginGroup(self._user_group(email))
        if token:
            self.settings.setValue("token", token)
        if refresh:
            self.settings.setValue("refresh", refresh)
        if user_info_dict:
            self.settings.setValue("user_info", json.dumps(user_info_dict))
        if encrypted_private_key:
            self.settings.setValue("private_key", encrypted_private_key)
        self.settings.endGroup()

    def get_user_data(self, email):
        """
        获取指定邮箱的用户数据，返回字典或 None。
        字典包含：token, refresh, user_info, private_key
        """
        group = self._user_group(email)
        if group not in self.settings.childGroups():
            return None
        self.settings.beginGroup(group)
        token = self.settings.value("token", "")
        refresh = self.settings.value("refresh", "")
        user_info_json = self.settings.value("user_info", "")
        private_key = self.settings.value("private_key", "")
        self.settings.endGroup()
        if token or user_info_json or private_key:
            try:
                user_info = json.loads(user_info_json) if user_info_json else {}
            except:
                user_info = {}
            return {
                'token': token,
                'refresh': refresh,
                'user_info': user_info,
                'private_key': private_key
            }
        return None

    def delete_user_data(self, email):
        """删除指定邮箱的用户数据（整个组）"""
        self.settings.remove(self._user_group(email))

    def set_current_user(self, email):
        """设置当前操作用户，用于旧方法存储"""
        self._current_email = email

    def save_token(self, token):
        if self._current_email:
            self.settings.beginGroup(self._user_group(self._current_email))
            self.settings.setValue("token", token)
            self.settings.endGroup()
        else:
            self.settings.setValue("token", token)

    def get_token(self):
        if self._current_email:
            self.settings.beginGroup(self._user_group(self._current_email))
            token = self.settings.value("token", "")
            self.settings.endGroup()
            return token
        return self.settings.value("token", "")

    def save_user(self, user_data):
        if self._current_email:
            self.settings.beginGroup(self._user_group(self._current_email))
            self.settings.setValue("user_info", json.dumps(user_data))
            self.settings.endGroup()
        else:
            self.settings.setValue("user_info", json.dumps(user_data))

    def get_user(self):
        if self._current_email:
            self.settings.beginGroup(self._user_group(self._current_email))
            user_json = self.settings.value("user_info", "")
            self.settings.endGroup()
            try:
                return json.loads(user_json) if user_json else {}
            except:
                return {}
        user_json = self.settings.value("user_info", "")
        try:
            return json.loads(user_json) if user_json else {}
        except:
            return {}

    def save_encrypted_private_key(self, email, encrypted_data):
        """保留，但内部改用新方法"""
        self.settings.beginGroup(self._user_group(email))
        self.settings.setValue("private_key", encrypted_data)
        self.settings.endGroup()

    def get_encrypted_private_key(self, email):
        self.settings.beginGroup(self._user_group(email))
        val = self.settings.value("private_key", "")
        self.settings.endGroup()
        return val

    def save_current_private_key(self, private_key):
        # 临时内存存储，不持久化
        self._current_private_key = private_key

    def get_current_private_key(self):
        return getattr(self, '_current_private_key', None)

    def clear(self):
        """清空所有数据（慎用）"""
        self.settings.clear()
        self._current_email = None
        self._current_private_key = None

# cache.py 末尾添加两个方法
    def set_last_user(self, email):
        """保存最后登录的用户邮箱"""
        self.settings.setValue("last_user", email)

    def get_last_user(self):
        """获取最后登录的用户邮箱"""
        return self.settings.value("last_user", "")

    def save_public_key(self, user_id: str, public_key: str):
        """保存单个公钥到持久化存储"""
        self.settings.beginGroup("public_keys")
        self.settings.setValue(user_id, public_key)
        self.settings.endGroup()

    def get_all_public_keys(self) -> dict:
        """加载所有已存储的公钥"""
        self.settings.beginGroup("public_keys")
        keys = self.settings.allKeys()
        result = {k: self.settings.value(k) for k in keys}
        self.settings.endGroup()
        return result

    def save_public_key(self, user_id: str, public_key: str):
        """保存单个公钥到持久化存储"""
        self.settings.beginGroup("public_keys")
        self.settings.setValue(user_id, public_key)
        self.settings.endGroup()

    def delete_public_key(self, user_id: str):
        """删除单个公钥（可选，用于好友删除时清理）"""
        self.settings.beginGroup("public_keys")
        self.settings.remove(user_id)
        self.settings.endGroup()

    def load_all_public_keys(self) -> dict:
        """加载所有已存储的公钥"""
        self.settings.beginGroup("public_keys")
        keys = self.settings.allKeys()
        result = {k: self.settings.value(k) for k in keys}
        self.settings.endGroup()
        return result