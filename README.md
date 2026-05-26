# 毕业设计项目：端到端加密聊天系统

这是一个基于 Django (后端) 和 PySide6 (客户端) 的实时聊天系统，支持端到端加密 (E2EE)、AI 助手集成以及文件传输。

## 核心功能

- **实时通信**: 基于 WebSocket (Django Channels) 的即时消息。
- **端到端加密**: 消息和文件使用 AES-GCM 对称加密，密钥通过 RSA-OAEP 非对称加密传输。
- **AI 助手**: 集成 DeepSeek 大模型，支持流式对话。
- **安全性**: 登录密码使用服务器公钥加密传输，支持 JWT 认证和验证码注册/找回密码。
- **多端同步**: 离线消息拉取，好友状态实时通知。
- **文件传输**: 支持加密文件上传和下载。

## 技术栈

- **后端**: Django, Django REST Framework, Django Channels, MySQL, Redis, Celery.
- **客户端**: PySide6 (Qt for Python), Requests, Cryptography.
- **加密**: RSA (2048位), AES-256-GCM, PBKDF2.

## 快速开始

### 后端设置

1.  **环境准备**:
    - 安装 Python 3.12+
    - 安装 Redis 和 MySQL
2.  **安装依赖**:
    ```bash
    cd chat_backend
    pip install -r ../requirements.txt
    ```
3.  **配置文件**:
    - 在 `chat_backend` 目录下创建 `.env` 文件，配置数据库和邮件信息（参考 `settings/development.py`）。
    - 生成 RSA 密钥对：
      ```bash
      # 生成私钥
      openssl genrsa -out private.pem 2048
      # 导出公钥
      openssl rsa -in private.pem -pubout -out public.pem
      ```
4.  **数据库迁移**:
    ```bash
    python manage.py migrate
    ```
5.  **启动服务**:
    ```bash
    python manage.py runserver
    ```

### 客户端设置

1.  **安装依赖**:
    ```bash
    cd chat_client
    pip install -r requirements.txt
    ```
2.  **运行应用**:
    ```bash
    python main.py
    ```

## 注意事项

- 确保 Redis 正在运行，否则 WebSocket 和任务队列将无法工作。
- 首次运行需要创建一个 AI 助手账号（可通过管理命令或手动创建）。
- 私钥文件 `private.pem` 严禁提交至代码仓库。

## 目录结构

- `chat_backend/`: Django 后端代码。
- `chat_client/`: PySide6 客户端代码。
- `chat_venv/`: 后端开发环境（建议自行创建）。
- `requirements.txt`: 项目全局依赖。
