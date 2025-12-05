from fastapi import APIRouter, Depends
from pydantic import BaseModel
from app.services.chat_service import AIChatService, get_ai_service

router = APIRouter()


# 1. 定义请求体模型
class QueryRequest(BaseModel):
    question: str
    db_source: str = "mysql"  # 预留字段，支持前端切换数据源


# 2. 修改接口接收方式
@router.post("/query")
async def query(
    request: QueryRequest,  # 改为接收 Pydantic 模型
    service: AIChatService = Depends(get_ai_service),
):
    # 调用 service 处理，传入整个 request 对象
    return service.process_message(request.question)
