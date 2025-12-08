from app.models.metadata import DataSource


async def build_ai_context_prompt(source_id: int) -> str:
    """
    核心功能：从数据库拉取【已激活】的表结构，并组装成 LLM 能看懂的 Prompt
    """
    # 1. 查出该数据源下，所有 is_active_for_ai=True 的表
    # 并把关联的 columns 也抓出来
    data_source = await DataSource.get_or_none(id=source_id).prefetch_related(
        "tables", "tables__columns"
    )

    if not data_source:
        return "Error: Data source not found."

    prompt_parts = []
    prompt_parts.append(f"数据库类型: {data_source.db_type}")
    prompt_parts.append("以下是可用的数据库表结构（Schema）：\n")

    active_tables = [t for t in data_source.tables if t.is_active_for_ai]

    if not active_tables:
        return "警告：当前没有启用任何表供 AI 查询。请先在后台配置数据字典白名单。"

    for table in active_tables:
        # 表头信息：利用人工修正后的 business_name
        t_name = table.name
        t_desc = table.business_name or table.original_comment or ""
        prompt_parts.append(f"表名: {t_name} ({t_desc})")
        prompt_parts.append("字段列表:")

        # 字段信息：只列出关键信息
        col_descs = []
        for col in table.columns:
            # 优先使用人工编辑的 comment，没有则用 raw comment，再没有就是空
            c_comment = col.comment or ""
            c_sample = f" (示例: {col.sample_values})" if col.sample_values else ""

            # 格式：- column_name (Type): 业务含义 (示例值)
            col_line = f"  - {col.name} ({col.field_type}): {c_comment}{c_sample}"
            if col.is_pk:
                col_line += " [主键]"
            col_descs.append(col_line)

        prompt_parts.append("\n".join(col_descs))
        prompt_parts.append("-" * 20)  # 分隔线

    return "\n".join(prompt_parts)
