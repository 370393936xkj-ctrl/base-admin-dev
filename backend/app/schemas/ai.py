from pydantic import BaseModel
from typing import List, Dict, Any, Optional


# 前端请求：只传一个问题
class ChatRequest(BaseModel):
    question: str
    # 如果你打算支持切换数据源，可以在这里加字段，比如：
    db_source: str = "mysql"


# 2. 后端响应模型 (可选，用于自动生成 Swagger 文档)
# 对应 service 返回的 data 部分结构
class ChatData(BaseModel):
    answer: str
    sql: str
    columns: List[str]
    rows: List[Dict[str, Any]]


# 后端响应：包含 SQL、数据结果、以及可能的错误信息
# class ChatResponse(BaseModel):
#     question: str
#     generated_sql: str
#     query_result: List[Dict[str, Any]]  # 返回的是即可以通过表格渲染的字典列表
#     error: Optional[str] = None


class ChatResponse(BaseModel):
    code: int
    message: str
    data: Optional[ChatData] = None
