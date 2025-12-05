from fastapi import APIRouter, Depends, HTTPException
from typing import List
from tortoise.transactions import in_transaction

from app.models.menu import Menu
from app.schemas.menu import MenuOut, MenuCreate, MenuUpdate
from app.api.deps import get_current_user
from app.models.user import User

router = APIRouter()


# 1. 获取菜单列表 (只返回未被逻辑删除的)
@router.get("/", response_model=List[MenuOut])
async def read_menus(current_user: User = Depends(get_current_user)):
    # 【关键】增加过滤条件：is_deleted=False
    return await Menu.filter(is_deleted=False).all().order_by("parent_id", "id")


# 2. 创建菜单
@router.post("/", response_model=MenuOut)
async def create_menu(
        menu_in: MenuCreate,
        current_user: User = Depends(get_current_user)
):
    # 检查 code 是否重复 (且未删除的)
    if await Menu.get_or_none(code=menu_in.code, is_deleted=False):
        raise HTTPException(400, "权限标识(code)已存在")

    return await Menu.create(**menu_in.model_dump())


# 3. 更新菜单
@router.put("/{menu_id}", response_model=MenuOut)
async def update_menu(
        menu_id: int,
        menu_in: MenuUpdate,
        current_user: User = Depends(get_current_user)
):
    # 只能更新未删除的
    menu = await Menu.get_or_none(id=menu_id, is_deleted=False)
    if not menu:
        raise HTTPException(404, "菜单不存在")

    # 检查 Code 重复
    if menu_in.code and menu_in.code != menu.code:
        if await Menu.get_or_none(code=menu_in.code, is_deleted=False):
            raise HTTPException(400, "权限标识(code)已存在")

    update_data = menu_in.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(menu, key, value)

    await menu.save()
    return menu


# 4. 删除菜单 (逻辑删除 - Soft Delete)
@router.delete("/{menu_id}")
async def delete_menu(
        menu_id: int,
        current_user: User = Depends(get_current_user)
):
    menu = await Menu.get_or_none(id=menu_id, is_deleted=False)
    if not menu:
        raise HTTPException(404, "菜单不存在")

    # 【核心逻辑】级联软删除
    # 1. 找出所有子孙节点的 ID
    ids_to_soft_delete = [menu_id]
    queue = [menu_id]

    while queue:
        current_id = queue.pop(0)
        # 查找所有未删除的子节点
        children = await Menu.filter(parent_id=current_id, is_deleted=False).all()
        for child in children:
            ids_to_soft_delete.append(child.id)
            queue.append(child.id)

    # 2. 批量更新状态为已删除
    # 使用事务确保数据一致性
    async with in_transaction():
        await Menu.filter(id__in=ids_to_soft_delete).update(is_deleted=True)

    return {"message": f"成功移入回收站 {len(ids_to_soft_delete)} 个菜单/按钮"}