from tortoise import fields, Model
from config import MAX_SLUG_LEN

# ===========================
# 数据库模型定义
# ===========================

class Links(Model):
    """短链接主表"""
    # Slug 是主键
    slug = fields.CharField(max_length=MAX_SLUG_LEN, pk=True)
    url = fields.TextField()
    views = fields.IntField(default=0)
    created_at = fields.DatetimeField(auto_now_add=True)
    
    # 反向关系定义
    stats: fields.ReverseRelation["LinkStats"]

    class Meta:
        table = "links"

class LinkStats(Model):
    """简单的访问统计表"""
    id = fields.IntField(pk=True)
    slug: fields.ForeignKeyRelation[Links] = fields.ForeignKeyField(
        "models.Links", related_name="stats"
    )
    user_agent = fields.TextField(null=True)
    ip_address = fields.TextField(null=True)
    referer = fields.TextField(null=True)
    time = fields.DatetimeField(auto_now_add=True)

    class Meta:
        table = "link_stats"