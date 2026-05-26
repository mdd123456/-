import requests
import logging
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

import json
from PySide6.QtWidgets import QMessageBox
logger = logging.getLogger(__name__)
class APIClient:
    BASE_URL = "http://127.0.0.1:8000/api"

    def __init__(self, token=None):
        self.session = requests.Session()
        self.token = token
        self.refresh_token = None
        self.user_id = None
        # 配置重试策略
        if token:
            self.session.headers.update({'Authorization': f'Bearer {token}'})
        retry = Retry(total=3, backoff_factor=1, status_forcelist=[500, 502, 503, 504])
        adapter = HTTPAdapter(max_retries=retry)
        self.session.mount('http://', adapter)
        self.session.mount('https://', adapter)

    def set_token(self, token):
        self.token = token
        if token:
            self.session.headers.update({'Authorization': f'Bearer {token}'})
        else:
            self.session.headers.pop('Authorization', None)

    def set_refresh_token(self, refresh_token):
        self.refresh_token = refresh_token

    def _refresh_access_token(self):
        if not self.refresh_token:
            return None
        url = self.BASE_URL + '/token/refresh/'
        old_auth = self.session.headers.pop('Authorization', None)
        try:
            response = self.session.post(url, json={'refresh': self.refresh_token}, timeout=10)
        finally:
            if old_auth:
                self.session.headers['Authorization'] = old_auth

        if response.status_code >= 400:
            return None
        try:
            data = response.json()
        except Exception:
            return None
        access = None
        if isinstance(data, dict):
            access = data.get('access')
        if not access:
            return None
        self.set_token(access)
        return access

    def _request(self, method, endpoint, _retried=False, **kwargs):
        url = self.BASE_URL + endpoint
        logger.debug("API请求: %s %s", method, url)
        try:
            response = self.session.request(method, url, timeout=10, **kwargs)
            logger.debug("API响应: 状态码=%s", response.status_code)
            try:
                res_data = response.json()
            except:
                res_data = {}

            if response.status_code == 401 and (not _retried) and self.refresh_token:
                new_access = self._refresh_access_token()
                if new_access:
                    return self._request(method, endpoint, _retried=True, **kwargs)

            if response.status_code >= 400:
                # 提取错误信息（兼容 DRF 的 error 格式）
                msg = res_data.get('message') or res_data.get('detail') or f"HTTP {response.status_code}"
                return {'success': False, 'message': msg, 'data': {}}

            # 成功时，如果响应体包含 'data' 字段，则将其作为业务数据
            if isinstance(res_data, dict) and 'data' in res_data:
                return {
                    'success': True,
                    'data': res_data['data'],
                    'message': res_data.get('message', '')
                }
            else:
                # 某些接口可能直接返回列表或其他格式
                return {'success': True, 'data': res_data, 'message': ''}
        except Exception as e:
            logger.exception("API请求异常: %s", e)
            return {'success': False, 'message': str(e), 'data': {}}

    # 认证相关
    def send_code(self, email, purpose):
        return self._request('POST', '/auth/send-code/', json={'email': email, 'purpose': purpose})

    def register(self, email, nickname, password, code, public_key=None):
        data = {
            'email': email,
            'nickname': nickname,
            'password': password,
            'code': code,
        }
        if public_key:
            data['public_key'] = public_key
        return self._request('POST', '/auth/register/', json=data)

    # api_client.py
    # api_client.py 中的 login 方法（清理后）

    def login(self, email, encrypted_password):
        """
        用户登录
        :param email: 用户邮箱
        :param encrypted_password: 服务器公钥加密后的密码
        """
        data = {
            'email': email,
            'encrypted_password': encrypted_password
        }

        # 临时移除 Authorization 头，因为登录接口不需要 token
        old_auth = self.session.headers.pop('Authorization', None)
        try:
            return self._request('POST', '/auth/login/', json=data)
        finally:
            if old_auth:
                self.session.headers['Authorization'] = old_auth


    def reset_password(self, email, code, new_password, public_key=None):
        data = {'email': email, 'code': code, 'new_password': new_password}
        if public_key:
            data['public_key'] = public_key
        return self._request('POST', '/auth/reset-password/', json=data)

    def get_current_user(self):
        return self._request('GET', '/users/me/')

    # 好友相关
    def search_users(self, keyword):
        return self._request('GET', '/users/search/', params={'q': keyword})

    # api_client.py - 找到send_friend_request方法，修改为
    def send_friend_request(self, friend_id):
        # 添加日志，打印传参
        print(f"发送好友请求：friend_id={friend_id}，类型={type(friend_id)}")
        return self._request('POST', '/friends/requests/send/', json={'friend_id': friend_id})

    def pending_requests(self):
        return self._request('GET', '/friends/requests/pending/')

    def respond_request(self, friendship_id, action):
        print(f"respond_request: friendship_id={friendship_id}, type={type(friendship_id)}")
        return self._request('POST', f'/friends/requests/{friendship_id}/respond/', json={'action': action})

    def friend_list(self):
        return self._request('GET', '/friends/')

    def delete_friend(self, friend_id):
        return self._request('DELETE', f'/friends/{friend_id}/')

    # 群组相关
    def create_group(self, name, announcement='', avatar=''):
        return self._request('POST', '/groups/create/', json={
            'name': name, 'announcement': announcement, 'avatar': avatar
        })

    def my_groups(self):
        return self._request('GET', '/groups/my/')

    def group_detail(self, group_id):
        return self._request('GET', f'/groups/{group_id}/')

    def add_member(self, group_id, user_id):
        return self._request('POST', f'/groups/{group_id}/members/add/', json={'user_id': user_id})

    def remove_member(self, group_id, user_id):
        return self._request('DELETE', f'/groups/{group_id}/members/{user_id}/remove/')

    def leave_group(self, group_id):
        return self._request('POST', f'/groups/{group_id}/leave/')

    # 消息相关
    def get_private_messages(self, friend_id, before=None, limit=50, params=None):
        logger.debug(f"API调用: get_private_messages, friend_id={friend_id}, before={before}, limit={limit}")
        # 构建查询参数
        query_params = {'user2_id': friend_id, 'limit': limit}
        if before:
            query_params['before'] = before
        if params:
            query_params.update(params)
        
        result = self._request('GET', '/messages/private/', params=query_params)
        logger.debug(f"API返回: 成功={result.get('success')}, 消息数={len(result.get('data', []))}")
        return result

    def get_group_messages(self, group_id, before=None, limit=50):
        params = {'group_id': group_id, 'limit': limit}
        if before:
            params['before'] = before
        return self._request('GET', '/messages/group/', params=params)

    def send_private_message(self, receiver_id, content):
        return self._request('POST', '/messages/send/', json={
            'receiver_type': 'private', 'receiver_id': receiver_id, 'content': content
        })

    def send_group_message(self, group_id, content):
        return self._request('POST', '/messages/send/', json={
            'receiver_type': 'group', 'receiver_id': group_id, 'content': content
        })

    # AI 相关
    def list_ai_sessions(self):
        return self._request('GET', '/ai/sessions/')

    def create_ai_session(self, title='新对话'):
        return self._request('POST', '/ai/sessions/create/', json={'title': title})

    def delete_ai_session(self, session_id):
        return self._request('DELETE', f'/ai/sessions/{session_id}/')

    def get_ai_messages(self, session_id, before=None, limit=50):
        params = {'limit': limit}
        if before:
            params['before'] = before
        return self._request('GET', f'/ai/sessions/{session_id}/messages/', params=params)

    def get_server_public_key(self):
        """获取用于密码加密的服务器公钥"""
        return self._request('GET', '/auth/server-public-key/')

    def get_public_key(self, user_id):
        """
        获取指定用户的公钥
        :param user_id: 用户ID (UUID 字符串)
        :return: 包含公钥的字典，格式如 {'success': True, 'public_key': '...'} 或错误信息
        """
        return self._request('GET', f'/users/{user_id}/public-key/')

    # ==================== 文件传输 API ====================
    def upload_file(self, file_name: str, file_size: int, file_hash: str,
                    file_data: str, receiver_id: str, receiver_type: str,
                    is_encrypted: bool = False, encrypted_key: str = '', iv: str = '',
                    encrypted_keys: dict = None):  # 新增
        payload = {
            'file_name': file_name,
            'file_size': file_size,
            'file_hash': file_hash,
            'file_data': file_data,
            'receiver_id': receiver_id,
            'receiver_type': receiver_type,
            'is_encrypted': is_encrypted,
            'encrypted_key': encrypted_key,
            'iv': iv,
        }
        if encrypted_keys:
            payload['encrypted_keys'] = encrypted_keys
        return self._request('POST', '/files/upload/', json=payload)
    def download_file(self, file_id: str):
        """下载文件"""
        return self._request('GET', f'/files/download/{file_id}/')

    def get_file_info(self, file_id: str):
        """获取文件信息"""
        return self._request('GET', f'/files/info/{file_id}/')

    def delete_file(self, file_id: str):
        """删除文件"""
        return self._request('DELETE', f'/files/{file_id}/')
