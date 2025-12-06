# app/schemas/config_schema.py
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any


# 1. 单个配置项的结构
class ConfigItem(BaseModel):
    key: str = Field(..., description="配置键名，如 db_host")
    value: Optional[str] = Field(None, description="配置值")
    description: Optional[str] = None
    is_sensitive: bool = False


# 2. 保存配置的请求参数
class SaveConfigReq(BaseModel):
    group: str = Field(..., description="配置分组，如 his_db")
    items: List[ConfigItem]


# 3. 测试数据库连接的请求参数
class TestDBReq(BaseModel):
    db_type: str = Field(..., description="数据库类型: mysql/oracle")
    db_host: str
    db_port: str
    db_user: str
    db_password: str
    # 兼容处理：Oracle叫service_name，MySQL叫db_name，前端统一传这个字段
    service_name: str = Field(..., description="数据库名或ServiceName")
