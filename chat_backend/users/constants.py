# users/constants.py
"""
用户相关常量定义，用于解决循环导入问题
"""

# AI用户的固定邮箱（和create_ai_user.py中创建的邮箱保持一致）
AI_USER_EMAIL = "ai@chat.system"

# AI用户的预设ID（可选：如果创建后要固定ID，可先定义，或创建后写入）
# 注意：如果是自增ID，建议先创建AI用户，再把实际生成的ID填到这里
AI_USER_ID = "00000000-0000-0000-0000-000000000001"  # 初始为None，创建AI用户后替换为实际ID（如 10001）

# AI用户的昵称常量
AI_USER_NICKNAME = "DeepSeek 助手"

# AI用户的默认密码（仅用于创建时，不对外暴露）
AI_USER_DEFAULT_PASSWORD = "123456"