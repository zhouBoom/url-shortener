from pydantic import BaseModel, HttpUrl
from typing import Optional

# ===========================
# Pydantic 数据校验模型
# ===========================

class LinkCreate(BaseModel):
    """
    创建短链接的请求体
    TODO: 这里的字段目前不完整，缺少自定义 alias 的支持
    """
    url: str  # 简化起见用 str，严格来说应该用 HttpUrl