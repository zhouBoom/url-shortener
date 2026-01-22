# ===========================
# 全局配置文件
# ===========================

# 数据库配置 (使用 SQLite)
DATABASE_URL = "sqlite://db.sqlite3"

# Slug 生成配置
MIN_SLUG_LEN = 4
MAX_AUTO_SLUG_LEN = 10
MAX_SLUG_LEN = 30
SLUG_ALLOWED_CHARS = "abcdefghijklmnopqrstuvwxyz0123456789"

# 保留字列表 (不允许作为 Slug)
INVALID_SLUGS = [
    "docs", "redoc", "api", "admin", "static", "qr", "stats"
]