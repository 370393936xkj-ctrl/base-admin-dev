from pydantic import BaseModel, ConfigDict, Field
from typing import List, Optional


# 1. 基础字段
class RoleBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=20)
    slug: str = Field(..., min_length=2, max_length=20, description="唯一标识，如 admin")
    description: Optional[str] = None


# 2. 创建角色入参
class RoleCreate(RoleBase):
    # 创建时可以直接分配菜单权限
    menu_ids: List[int] = []


# 3. 更新角色入参
class RoleUpdate(BaseModel):
    name: Optional[str] = None
    slug: Optional[str] = None
    description: Optional[str] = None
    menu_ids: Optional[List[int]] = None  # 如果传了，就覆盖旧权限


# 4. 返回出参
class RoleOut(RoleBase):
    id: int
    # 这里我们暂时不返回具体的 menus 列表，防止数据包太大
    # 前端如果需要回显权限，单独调接口或根据需求再加

    model_config = ConfigDict(from_attributes=True)