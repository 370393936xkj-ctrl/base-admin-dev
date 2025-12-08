from tortoise import fields, models


class DataSource(models.Model):
    """
    数据源配置表：存放医院数据库的连接信息
    """

    id = fields.IntField(pk=True)
    name = fields.CharField(max_length=100, description="连接名称，如：市一医院HIS")
    db_type = fields.CharField(max_length=20, description="mysql/postgresql")

    # 使用 JSONField 存储 host, port, user, password 等配置
    # 注意：生产环境建议对 password 进行加密处理，或者仅存储引用
    config = fields.JSONField(description="数据库连接配置")

    created_at = fields.DatetimeField(auto_now_add=True)
    updated_at = fields.DatetimeField(auto_now=True)

    # 反向关系：一个数据源包含多个表
    tables: fields.ReverseRelation["MetaTable"]

    class Meta:
        table = "base_data_sources"
        table_description = "用户配置的数据库连接源"


class MetaTable(models.Model):
    """
    表元数据：存放扫描到的表，以及人为/AI 补充的业务含义
    """

    id = fields.IntField(pk=True)

    # 外键关联到 DataSource
    data_source = fields.ForeignKeyField(
        "models.DataSource", related_name="tables", on_delete=fields.CASCADE
    )

    name = fields.CharField(max_length=100, description="物理表名，如 zy_br_info")
    original_comment = fields.CharField(
        max_length=255, null=True, description="数据库原始注释"
    )

    # --- AI 增强字段 ---
    business_name = fields.CharField(
        max_length=100, null=True, description="业务名称，如：住院病人信息表"
    )
    description = fields.TextField(null=True, description="AI生成的详细表用途描述")

    # 白名单开关：只有为 True 的表才会进入 Prompt
    is_active_for_ai = fields.BooleanField(
        default=False, description="是否允许AI查询此表"
    )

    updated_at = fields.DatetimeField(auto_now=True)

    # 反向关系
    columns: fields.ReverseRelation["MetaColumn"]

    class Meta:
        table = "base_meta_tables"
        unique_together = (("data_source", "name"),)  # 同一个源下表名唯一


class MetaColumn(models.Model):
    """
    字段元数据：存放扫描到的字段，以及最关键的‘字段含义’
    """

    id = fields.IntField(pk=True)

    # 外键关联到 MetaTable
    table = fields.ForeignKeyField(
        "models.MetaTable", related_name="columns", on_delete=fields.CASCADE
    )

    name = fields.CharField(max_length=100, description="物理字段名，如 zyh")
    field_type = fields.CharField(max_length=50, description="字段类型，如 VARCHAR(20)")
    is_pk = fields.BooleanField(default=False, description="是否主键")
    is_nullable = fields.BooleanField(default=True, description="是否可空")

    # --- AI 增强字段 ---
    # 这是最关键的字段：如果原始注释为空，我们稍后会用 AI 自动把 "住院号" 填进去
    comment = fields.CharField(
        max_length=255, null=True, description="字段业务含义(最终喂给AI的内容)"
    )

    # 采样数据，帮助 AI 理解枚举值 (如 status: '1', '2')
    sample_values = fields.CharField(
        max_length=500, null=True, description="前几行采样数据"
    )

    class Meta:
        table = "base_meta_columns"
        unique_together = (("table", "name"),)
