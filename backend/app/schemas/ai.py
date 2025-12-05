from pydantic import BaseModel
from typing import List, Dict, Any, Optional


# 前端请求：只传一个问题
class ChatRequest(BaseModel):
    question: str


# 后端响应：包含 SQL、数据结果、以及可能的错误信息
class ChatResponse(BaseModel):
    question: str
    generated_sql: str
    query_result: List[Dict[str, Any]]  # 返回的是即可以通过表格渲染的字典列表
    error: Optional[str] = None
