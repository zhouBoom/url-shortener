import re
import qrcode
import validators
from secrets import choice
from random import randint
from io import BytesIO
from fastapi.responses import StreamingResponse
from tortoise.exceptions import DoesNotExist

# 跨文件调用
from models import Links
from config import (
    MIN_SLUG_LEN, 
    MAX_AUTO_SLUG_LEN, 
    SLUG_ALLOWED_CHARS, 
    INVALID_SLUGS
)

async def link_exists(slug: str) -> bool:
    return await Links.exists(slug=slug)

def gen_random_slug():
    """生成随机的 Slug"""
    length = randint(MIN_SLUG_LEN, MAX_AUTO_SLUG_LEN)
    return "".join(choice(SLUG_ALLOWED_CHARS) for _ in range(length))

async def get_unique_slug():
    """循环生成直到找到一个未被占用的 Slug"""
    while True:
        slug = gen_random_slug()
        if slug not in INVALID_SLUGS and not await link_exists(slug):
            return slug

def is_valid_url(url: str) -> bool:
    # 简单的 URL 补全和校验
    if not re.match(r"^https?://", url):
        url = "http://" + url
    return validators.url(url)

# ===========================
# 核心业务逻辑
# ===========================

async def create_short_link(url: str, host: str, custom_alias: str = None):
    """
    创建短链接逻辑
    支持自定义别名和随机生成
    """
    # URL 格式处理
    final_url = url if re.match(r"^https?://", url) else "http://" + url
    
    if not validators.url(final_url):
         raise ValueError("Invalid URL format")

    # 处理 Slug
    if custom_alias:
        slug = custom_alias
        # 校验别名是否被占用或在无效列表中
        if slug in INVALID_SLUGS or await link_exists(slug):
            raise ValueError(f"Custom alias '{slug}' is already taken or invalid")
    else:
        # 生成随机 Slug
        slug = await get_unique_slug()
    
    # 存入数据库
    await Links.create(slug=slug, url=final_url)

    return {
        "slug": slug,
        "original_url": final_url,
        "short_link": f"{host}/{slug}",
        "qr_link": f"{host}/{slug}/qr"
    }

async def generate_qr_img(slug: str, host: str):
    link = f"{host}/{slug}"
    img = qrcode.make(link)
    buf = BytesIO()
    img.save(buf)
    buf.seek(0)
    return StreamingResponse(buf, media_type="image/jpeg")