# app/models/sys_config.py

from tortoise import fields, models


class SysConfig(models.Model):
    """
    系统配置表
    用于存储：
    1. LLM 设置 (OpenAI/DeepSeek Key, Model Name)
    2. HIS 数据库连接设置 (Oracle/MySQL IP, Port, User...)
    """

    # 主键 ID
    id = fields.IntField(pk=True)

    # 分组标识：例如 'llm_setting' 或 'his_db_setting'
    group = fields.CharField(max_length=50, index=True, description="配置分组")

    # 配置键：例如 'api_key', 'db_host'
    key = fields.CharField(
        max_length=100, unique=True, index=True, description="配置键名"
    )

    # 配置值：存储实际的配置内容
    value = fields.TextField(null=True, description="配置值")

    # 描述：用于前端展示
    description = fields.CharField(max_length=200, null=True, description="中文描述")

    # 是否敏感：True 代表前端显示时需要脱敏
    is_sensitive = fields.BooleanField(default=False, description="是否敏感信息")

    # 是否启用
    is_active = fields.BooleanField(default=True, description="是否启用")

    # 自动记录时间
    created_at = fields.DatetimeField(auto_now_add=True)
    updated_at = fields.DatetimeField(auto_now=True)

    class Meta:
        table = "sys_config"
        table_description = "系统全局配置表"

    def __str__(self):
        return f"[{self.group}] {self.key}"
