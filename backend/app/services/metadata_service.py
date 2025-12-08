from tortoise.transactions import atomic
from app.models.metadata import DataSource, MetaTable, MetaColumn
from app.schemas.database_schema import DBConnectionReq, TableMetadata
from typing import List


@atomic()
async def save_schema_to_db(
    conn_req: DBConnectionReq, source_name: str, tables: List[TableMetadata]
):
    """
    将扫描到的元数据保存到 Base-Admin 本地数据库
    :param conn_req: 数据库连接配置 (Host, User...)
    :param source_name: 数据源名称 (用户给它起的名字，如 '市一医院HIS')
    :param tables: 扫描出来的表结构列表
    """

    # 1. 保存或更新数据源配置 (DataSource)
    # 我们用 source_name 作为唯一标识，实际项目中可能需要更严谨的判断
    data_source, created = await DataSource.get_or_create(
        name=source_name,
        defaults={
            "db_type": conn_req.db_type,
            "config": conn_req.dict(),  # 注意：生产环境建议加密密码
        },
    )

    # 如果是已存在的数据源，更新一下配置（比如密码改了）
    if not created:
        data_source.config = conn_req.dict()
        data_source.db_type = conn_req.db_type
        await data_source.save()

    print(f"✅ 数据源 [{source_name}] 已就绪 (ID: {data_source.id})")

    # 2. 遍历保存表 (MetaTable)
    for t_data in tables:
        # 在该数据源下查找表，找不到就创建
        meta_table, _ = await MetaTable.get_or_create(
            data_source=data_source,
            name=t_data.name,
            defaults={
                "original_comment": t_data.comment,
                # 初始阶段：如果没有原始注释，业务名称先留空，等用户或AI填
                "business_name": t_data.comment if t_data.comment else None,
            },
        )

        # 如果是重新扫描，更新一下原始注释
        if meta_table.original_comment != t_data.comment:
            meta_table.original_comment = t_data.comment
            await meta_table.save()

        # 3. 遍历保存字段 (MetaColumn)
        for c_data in t_data.columns:
            # 这里的 comment 是我们上一轮扫描出来的原始注释
            # 我们把它直接填入 MetaColumn.comment (即喂给AI的最终字段)
            # 逻辑：如果原始库有注释，直接用；如果没有，存为 None

            await MetaColumn.update_or_create(
                table=meta_table,
                name=c_data.name,
                defaults={
                    "field_type": c_data.type,
                    "is_pk": c_data.is_primary_key,
                    "is_nullable": c_data.nullable,
                    "comment": c_data.comment,  # 这里直接存入，不做 AI 处理
                },
            )

    return data_source
