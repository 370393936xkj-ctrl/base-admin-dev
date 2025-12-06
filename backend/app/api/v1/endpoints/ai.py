# app/api/v1/endpoints/ai.py

from fastapi import APIRouter, Depends, HTTPException

# 1. 👇 这里从 schemas 文件夹导入，而不是在下面重写
from app.schemas.ai import ChatRequest
from app.services.chat_service import AIChatService, get_ai_service

router = APIRouter()


# 2. 👇 使用导入的 ChatRequest
@router.post("/query")
async def query(
    request: ChatRequest,
    service: AIChatService = Depends(get_ai_service),
):
    try:
        # service.process_message 是异步的，记得加 await
        # 注意：这里传给 service 的是字符串 question
        result = await service.process_message(request.question)
        return result

    except Exception as e:
        print(f"❌ Controller Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))
