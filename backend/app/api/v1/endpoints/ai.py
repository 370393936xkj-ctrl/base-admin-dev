# app/api/v1/endpoints/ai.py

from fastapi import APIRouter, Depends, HTTPException
from app.schemas.ai import ChatRequest
from app.services.chat_service import AIChatService, get_ai_service

router = APIRouter()


@router.post("/query")
async def query(
    request: ChatRequest,
    service: AIChatService = Depends(get_ai_service),
):
    try:
        # ✅ 修正：传入 source_id 和 question 两个参数
        result = await service.process_message(
            source_id=request.source_id, message=request.question
        )
        return result

    except Exception as e:
        print(f"❌ Controller Error: {e}")
        # 建议把 e 的具体信息打印出来，方便调试
        import traceback

        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))
