from sqlalchemy import create_engine, inspect
from app.schemas.database_schema import DBConnectionReq, TableMetadata, ColumnMetadata


def scan_database_metadata(conn_config: DBConnectionReq):
    """
    连接目标数据库并扫描所有表和视图的结构
    """
    try:
        # 1. 创建临时的数据库引擎
        engine = create_engine(conn_config.get_url())
        inspector = inspect(engine)

        result_tables = []

        # 2. 获取所有表名和视图名
        # 注意：Base-Admin 策略是“视图优先”，所以我们把视图也拿出来
        all_table_names = inspector.get_table_names()
        all_view_names = inspector.get_view_names()

        # 合并列表，为了后续处理方便，可以用一个 dict 标记谁是 View
        all_items = [(name, False) for name in all_table_names] + [
            (name, True) for name in all_view_names
        ]

        for table_name, is_view in all_items:
            # 获取表注释 (有些旧版 DB 可能不支持，需要 try-except 容错)
            try:
                table_comment = inspector.get_table_comment(table_name).get("text")
            except:
                table_comment = None

            # 获取列信息
            columns_data = []
            columns = inspector.get_columns(table_name)
            pk_constraint = inspector.get_pk_constraint(table_name)
            pk_cols = (
                pk_constraint.get("constrained_columns", []) if pk_constraint else []
            )

            for col in columns:
                columns_data.append(
                    ColumnMetadata(
                        name=col["name"],
                        type=str(col["type"]),
                        nullable=col.get("nullable", True),
                        comment=col.get("comment"),  # 这里是最值钱的数据
                        is_primary_key=col["name"] in pk_cols,
                    )
                )

            result_tables.append(
                TableMetadata(
                    name=table_name,
                    comment=table_comment,
                    is_view=is_view,
                    columns=columns_data,
                )
            )

        return result_tables

    except Exception as e:
        # 实际项目中建议记录日志
        print(f"扫描失败: {str(e)}")
        raise e
