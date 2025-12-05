from pydantic import BaseModel, ConfigDict,Field
from datetime import datetime
from typing import List,Optional
from app.schemas.role import RoleOut

# 基础模型：包含共享的字段
class UserBase(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    # email: Optional[str] = None # 如果有邮箱字段可以在这里加

# 创建用户时需要传的字段 (包含密码)
class UserCreate(UserBase):
    password: str = Field(..., min_length=6)
    role_ids: List[int] = []  # 允许创建时直接分配角色ID

# 更新用户时的入参 (所有字段都是选填的)
class UserUpdate(BaseModel):
    username: Optional[str] = None
    password: Optional[str] = None # 如果不传就不改密码
    is_active: Optional[bool] = None # 预留字段：禁用/启用
    role_ids: Optional[List[int]] = None # 如果传了，就覆盖原有角色

# 返回给前端的用户信息 (绝对不能包含密码！)
class UserOut(UserBase):
    id: int
    created_at: datetime
    # 2. 【新增】增加 roles 字段，它是一个 RoleOut 的列表
    # 默认值给个空列表 []，防止报错
    roles: List[RoleOut] = []
    is_active: bool
    # 这一行配置很重要，允许 Pydantic 直接读取 ORM 对象
    model_config = ConfigDict(from_attributes=True)