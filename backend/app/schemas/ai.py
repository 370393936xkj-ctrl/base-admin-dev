from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional


# 1. 前端请求模型
class ChatRequest(BaseModel):
    question: str = Field(..., description="用户的自然语言问题")

    # 🌟 关键修改：新增 source_id，必填
    # 对应 base_data_sources 表的 ID，告诉后端去查哪个库
    source_id: int = Field(..., description="目标数据源ID")


# 2. 数据部分模型 (对应 Service 返回的 data 字段)
class ChatData(BaseModel):
    answer: str
    sql: str
    columns: List[str] = []
    rows: List[Dict[str, Any]] = []


# 3. 统一响应模型 (Wrapper)
class ChatResponse(BaseModel):
    code: int
    message: str
    data: Optional[ChatData] = None
