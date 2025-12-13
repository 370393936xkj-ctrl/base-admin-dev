from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional, List
from app.services.context_builder import build_ai_context_prompt
from app.models.metadata import DataSource


# 引入 Schema
from app.schemas.database_schema import (
    DBConnectionReq,
    ScanResultResp,
    DataSourceResponse,
    TableResponse,  # 确保这些在 schema 文件里定义了
)

# 引入 Services
from app.services.db_scanner import scan_database_metadata
from app.services.metadata_service import save_schema_to_db

# 引入 Models (用于查询和更新)
from app.models.metadata import DataSource, MetaColumn

router = APIRouter()


# --- Request Models ---
class ScanAndSaveReq(BaseModel):
    connection: DBConnectionReq
    source_name: str


class UpdateColumnReq(BaseModel):
    comment: Optional[str] = None
    sample_values: Optional[str] = None


# --- API Endpoints ---


# 定义一个简单的响应模型
class DataSourceSimpleResp(BaseModel):
    id: int
    name: str
    db_type: str

    class Config:
        from_attributes = True


@router.get("/list", response_model=List[DataSourceSimpleResp])
async def api_list_data_sources():
    """
    获取所有已配置的数据源列表（用于前端下拉框切换）
    """
    sources = await DataSource.all().values("id", "name", "db_type")
    return [DataSourceSimpleResp(**s) for s in sources]


@router.post("/test-and-scan", response_model=ScanResultResp)
async def api_scan_database(conn_config: DBConnectionReq):
    """
    仅测试连接并查看结果（不保存）
    """
    try:
        tables = scan_database_metadata(conn_config)
        return {"success": True, "tables": tables}
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"扫描失败: {str(e)}")


@router.post("/sync-metadata")
async def api_sync_metadata(req: ScanAndSaveReq):
    """
    扫描数据库 -> 保存到 Base-Admin 本地表
    """
    try:
        print(f"正在扫描数据库: {req.source_name}...")
        scanned_tables = scan_database_metadata(req.connection)

        print(f"扫描完成，共 {len(scanned_tables)} 张表，开始入库...")
        data_source = await save_schema_to_db(
            conn_req=req.connection, source_name=req.source_name, tables=scanned_tables
        )

        return {
            "success": True,
            "message": f"成功同步数据源 [{req.source_name}]",
            "source_id": data_source.id,
            "table_count": len(scanned_tables),
        }
    except Exception as e:
        import traceback

        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"同步失败: {str(e)}")


@router.get("/metadata/{source_id}", response_model=DataSourceResponse)
async def api_get_metadata(source_id: int):
    """
    获取指定数据源下的所有表和字段信息（用于前端展示数据字典）
    """
    # prefetch_related 是 Tortoise ORM 避免 N+1 查询的关键
    data_source = await DataSource.get_or_none(id=source_id).prefetch_related(
        "tables", "tables__columns"
    )

    if not data_source:
        raise HTTPException(status_code=404, detail="数据源不存在")

    return data_source


@router.patch("/column/{column_id}")
async def api_update_column(column_id: int, req: UpdateColumnReq):
    """
    更新字段的业务含义（人工或AI修正后保存）
    """
    col = await MetaColumn.get_or_none(id=column_id)
    if not col:
        raise HTTPException(status_code=404, detail="字段不存在")

    # 只更新传入的非空字段
    if req.comment is not None:
        col.comment = req.comment
    if req.sample_values is not None:
        col.sample_values = req.sample_values

    await col.save()
    return {"success": True, "message": "更新成功"}


class UpdateTableReq(BaseModel):
    business_name: Optional[str] = None
    description: Optional[str] = None
    is_active_for_ai: Optional[bool] = None  # 👈 关键字段：开关


@router.patch("/table/{table_id}")
async def api_update_table(table_id: int, req: UpdateTableReq):
    """
    更新表级别的配置（如：开启/关闭 AI 可见性）
    """
    from app.models.metadata import MetaTable

    table = await MetaTable.get_or_none(id=table_id)
    if not table:
        raise HTTPException(status_code=404, detail="表不存在")

    # 动态更新字段
    if req.business_name is not None:
        table.business_name = req.business_name
    if req.description is not None:
        table.description = req.description
    if req.is_active_for_ai is not None:
        table.is_active_for_ai = req.is_active_for_ai

    await table.save()
    return {
        "success": True,
        "message": "表配置更新成功",
        "is_active": table.is_active_for_ai,
    }


@router.get("/debug/ai-prompt/{source_id}")
async def api_debug_prompt(source_id: int):
    """
    调试专用：查看生成的 Prompt 长什么样
    """
    prompt = await build_ai_context_prompt(source_id)
    return {"prompt": prompt}
