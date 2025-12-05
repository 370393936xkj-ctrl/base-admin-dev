from pydantic import BaseModel, ConfigDict, Field
from typing import List, Optional


# 1. 基础字段
class MenuBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=20)
    code: str = Field(..., description="权限标识，如 sys:user:add")
    type: str = Field(..., pattern="^(menu|button)$", description="类型: menu 或 button")
    path: Optional[str] = None
    icon: Optional[str] = None
    parent_id: int = 0
    sort: int = 0  # (可选) 排序字段，暂时先留着


# 2. 创建入参
class MenuCreate(MenuBase):
    pass


# 3. 更新入参
class MenuUpdate(BaseModel):
    name: Optional[str] = None
    code: Optional[str] = None
    type: Optional[str] = None
    path: Optional[str] = None
    icon: Optional[str] = None
    parent_id: Optional[int] = None
    sort: Optional[int] = None


# 4. 返回出参
class MenuOut(MenuBase):
    id: int
    children: List['MenuOut'] = []  # 用于递归嵌套，Pydantic 支持自引用

    model_config = ConfigDict(from_attributes=True)


# 5. 权限聚合返回 (保持不变，给 user/me/permissions 用的)
class PermissionResponse(BaseModel):
    menus: List[MenuOut]
    permissions: List[str]