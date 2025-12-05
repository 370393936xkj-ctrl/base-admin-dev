from fastapi import APIRouter, Depends, HTTPException
from typing import List
from tortoise.transactions import in_transaction

from app.models.role import Role
from app.models.menu import Menu
from app.schemas.role import RoleOut, RoleCreate, RoleUpdate
from app.api.deps import get_current_user
from app.models.user import User

router = APIRouter()


# 1. 获取角色列表
@router.get("/", response_model=List[RoleOut])
async def read_roles(current_user: User = Depends(get_current_user)):
    return await Role.filter(is_deleted=False).all()


# 2. 创建角色
@router.post("/", response_model=RoleOut)
async def create_role(
        role_in: RoleCreate,
        current_user: User = Depends(get_current_user)
):
    # 检查标识是否存在
    if await Role.get_or_none(slug=role_in.slug):
        raise HTTPException(400, "角色标识(slug)已存在")

    async with in_transaction():
        # A. 创建本体
        role = await Role.create(
            name=role_in.name,
            slug=role_in.slug,
            description=role_in.description
        )
        # B. 关联菜单
        if role_in.menu_ids:
            menus = await Menu.filter(id__in=role_in.menu_ids)
            await role.menus.add(*menus)

    return role


# 3. 更新角色
@router.put("/{role_id}", response_model=RoleOut)
async def update_role(
        role_id: int,
        role_in: RoleUpdate,
        current_user: User = Depends(get_current_user)
):
    # 【修复 1】增加 is_deleted=False 检查
    # 防止有人通过 API 强行修改已经“逻辑删除”的角色数据
    role = await Role.get_or_none(id=role_id, is_deleted=False)
    if not role:
        raise HTTPException(404, "角色不存在")

    async with in_transaction():
        # A. 更新基础字段
        if role_in.name: role.name = role_in.name
        if role_in.slug: role.slug = role_in.slug
        if role_in.description: role.description = role_in.description
        await role.save()

        # B. 更新权限 (全量覆盖)
        if role_in.menu_ids is not None:
            await role.menus.clear()  # 先清空旧权限

            # 【修复 2】只关联 "未删除" 的菜单
            # 防止关联到已经逻辑删除的脏数据菜单
            new_menus = await Menu.filter(id__in=role_in.menu_ids, is_deleted=False)
            await role.menus.add(*new_menus)  # 再添加新权限

    return role


# 4. 删除角色
@router.delete("/{role_id}")
async def delete_role(
        role_id: int,
        current_user: User = Depends(get_current_user)
):
    role = await Role.get_or_none(id=role_id, is_deleted=False)
    if not role:
        raise HTTPException(404, "角色不存在")

    # 防止删除超级管理员
    if role.slug == 'admin':
        raise HTTPException(400, "不能删除超级管理员角色")

    role.is_deleted = True
    await role.save()
    return {"message": "删除成功"}


# 5. 【新增】获取单个角色的菜单ID列表 (用于前端“编辑”时回显树形勾选框)
@router.get("/{role_id}/menus", response_model=List[int])
async def get_role_menus(
        role_id: int,
        current_user: User = Depends(get_current_user)
):
    # 【修复 3】增加 is_deleted=False 检查
    # 如果角色被删了，就不应该能查到它的权限
    role = await Role.get_or_none(id=role_id, is_deleted=False)
    if not role:
        raise HTTPException(404, "角色不存在")

    # 【修复 4】只返回 "未删除" 的菜单 ID
    # 过滤掉那些已经被删掉、但还残留在关联表里的菜单 ID
    menus = await role.menus.filter(is_deleted=False).all()

    return [m.id for m in menus]