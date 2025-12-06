# app/api/endpoints/config.py
from fastapi import APIRouter, HTTPException
from app.services.config_service import ConfigService
from app.core.db_manager import HISDatabaseManager
from app.schemas.config_schema import SaveConfigReq, TestDBReq

router = APIRouter()


@router.get("/list/{group}")
async def get_configs(group: str):
    """
    获取指定分组的配置
    前端回显使用。敏感字段会自动解密（如果需要在前端显示明文）或者保持加密状态（视业务需求而定）。
    通常我们会返回真实值，但在前端输入框里显示为 password 类型。
    """
    # 获取字典格式的配置 { 'db_host': '...', 'db_user': '...' }
    data = await ConfigService.get_config_dict(group)
    return {"code": 200, "message": "success", "data": data}


@router.post("/save")
async def save_configs(req: SaveConfigReq):
    """
    保存配置 (支持批量保存)
    """
    try:
        # 遍历前端发来的每一项配置进行保存
        for item in req.items:
            await ConfigService.set_config(
                group=req.group,
                key=item.key,
                value=item.value,
                is_sensitive=item.is_sensitive,
                description=item.description,
            )

        # 如果是保存数据库配置，可以顺便让连接池刷新一下（可选）
        if req.group == "his_db":
            # 这里可以触发一个事件，或者下次连接时自动重连，目前暂不需要额外操作
            pass

        return {"code": 200, "message": "配置已保存"}
    except Exception as e:
        # 生产环境建议记录日志 log.error(str(e))
        raise HTTPException(status_code=500, detail=f"保存失败: {str(e)}")


@router.post("/test-db")
async def test_db_connection(req: TestDBReq):
    """
    测试数据库连接 (不保存配置，仅测试连通性)
    """
    try:
        # 将 Pydantic 对象转为字典
        config_dict = req.model_dump()  # Pydantic v2 写法，如果是 v1 用 .dict()

        # 调用我们在上一步写的 Manager 进行测试
        result = await HISDatabaseManager.test_connection(config_dict)

        return {"code": 200, "message": "连接成功！", "data": result}
    except Exception as e:
        # 捕获连接失败的具体原因（比如 密码错误、IP不通）
        return {"code": 500, "message": f"连接失败: {str(e)}", "data": False}
