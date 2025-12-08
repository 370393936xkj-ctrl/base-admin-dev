from pydantic import BaseModel, Field
from typing import List, Optional


# 1. 接收前端传来的连接配置
class DBConnectionReq(BaseModel):
    db_type: str = Field(..., description="数据库类型: mysql, postgresql, mssql")
    host: str
    port: int
    user: str
    password: str
    db_name: str

    # 构造 SQLAlchemy 连接字符串的辅助方法
    def get_url(self) -> str:
        if self.db_type == "mysql":
            # 需要安装 pymysql: pip install pymysql
            return f"mysql+pymysql://{self.user}:{self.password}@{self.host}:{self.port}/{self.db_name}"
        elif self.db_type == "postgresql":
            # 需要安装 psycopg2: pip install psycopg2-binary
            return f"postgresql+psycopg2://{self.user}:{self.password}@{self.host}:{self.port}/{self.db_name}"
        # 这里可以根据需要扩展其他数据库
        raise ValueError("不支持的数据库类型")


# 2. 返回给前端的字段元数据
class ColumnMetadata(BaseModel):
    name: str
    type: str
    nullable: bool
    comment: Optional[str] = None  # 重点：这是给 AI 看的关键信息
    is_primary_key: bool = False


# 3. 返回给前端的表元数据
class TableMetadata(BaseModel):
    name: str
    comment: Optional[str] = None
    is_view: bool = False  # 区分是表还是视图
    columns: List[ColumnMetadata] = []


class ScanResultResp(BaseModel):
    success: bool
    tables: List[TableMetadata]


# --- 新增：用于 GET 查询返回的 Schema ---


class ColumnResponse(BaseModel):
    id: int
    name: str
    field_type: str
    is_pk: bool
    # 这两个是最关键的，前端要允许编辑
    comment: Optional[str] = None
    sample_values: Optional[str] = None

    class Config:
        from_attributes = True  # 允许从 ORM 对象读取


class TableResponse(BaseModel):
    id: int
    name: str
    original_comment: Optional[str] = None
    # 业务增强字段
    business_name: Optional[str] = None
    description: Optional[str] = None
    is_active_for_ai: bool
    # 嵌套字段列表
    columns: List[ColumnResponse] = []

    class Config:
        from_attributes = True


class DataSourceResponse(BaseModel):
    id: int
    name: str
    db_type: str
    # 嵌套表列表
    tables: List[TableResponse] = []

    class Config:
        from_attributes = True
