from fastapi import APIRouter, Depends,HTTPException, status
from typing import List
from tortoise.transactions import in_transaction

from app.schemas.user import UserOut,UserCreate, UserUpdate
from app.models.user import User
from app.models.role import Role
from app.models.menu import Menu
from app.api.deps import get_current_user
from app.core.security import get_password_hash
from app.schemas.menu import PermissionResponse # 【新增】导入
from tortoise.query_utils import Prefetch
router = APIRouter()


@router.get("/me/permissions", response_model=PermissionResponse)
async def get_my_permissions(current_user: User = Depends(get_current_user)):
    """
    获取当前登录用户的所有菜单和按钮权限
    (性能优化版：使用跨表查询，将 N+1 次查询减少为 1 次)
    """

    # 【核心优化】一句代码查完所有数据
    # 逻辑翻译：
    # 1. roles__users__id=current_user.id -> 菜单所属的角色，其关联的用户ID必须是当前用户
    # 2. roles__is_deleted=False -> 关联的角色必须没被删除
    # 3. is_deleted=False & is_active=True -> 菜单本身必须有效
    # 4. distinct() -> 去重 (因为不同角色可能有相同菜单，数据库层面直接去重)
    all_items = await Menu.filter(
        roles__users__id=current_user.id,
        roles__is_deleted=False,
        is_deleted=False,
        is_active=True
    ).distinct()

    # 接下来只是内存里的数据分类，速度极快
    unique_menus = {}
    permissions = set()

    for item in all_items:
        if item.type == 'menu':
            unique_menus[item.id] = item
        elif item.type == 'button':
            permissions.add(item.code)

    return {
        "menus": list(unique_menus.values()),
        "permissions": list(permissions)
    }


# 1. 获取所有用户列表
# response_model=List[UserOut]: 告诉 FastAPI 返回的是一个列表，且每个元素都要过滤掉密码
# Depends(get_current_user): 只有登录的用户才能访问这个接口
@router.get("/", response_model=List[UserOut])
async def read_users(
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(get_current_user)
):
    return await User.filter(is_deleted=False) \
        .offset(skip).limit(limit) \
        .prefetch_related(
        Prefetch("roles", queryset=Role.filter(is_deleted=False))
    )

# 2. 创建用户
@router.post("/", response_model=UserOut)
async def create_user(
        user_in: UserCreate,
        current_user: User = Depends(get_current_user)
):
    # 检查用户名是否存在
    if await User.get_or_none(username=user_in.username):
        raise HTTPException(400, "用户名已存在")

    # 开启数据库事务（确保创建用户和关联角色同时成功，要么同时失败）
    async with in_transaction():
        # A. 创建用户
        user = await User.create(
            username=user_in.username,
            password_hash=get_password_hash(user_in.password)
        )

        # B. 关联角色
        if user_in.role_ids:
            roles = await Role.filter(id__in=user_in.role_ids)
            await user.roles.add(*roles)

    # 重新查一遍（为了返回最新的关联数据）
    return await User.get(id=user.id).prefetch_related("roles")


# 3. 更新用户
@router.put("/{user_id}", response_model=UserOut)
async def update_user(
        user_id: int,
        user_in: UserUpdate,
        current_user: User = Depends(get_current_user)
):
    user = await User.get_or_none(id=user_id, is_deleted=False)
    if not user:
        raise HTTPException(404, "用户不存在")

    async with in_transaction():
        # A. 更新基础信息
        if user_in.username:
            user.username = user_in.username
        if user_in.password:
            user.password_hash = get_password_hash(user_in.password)
        if user_in.is_active is not None:
            user.is_active = user_in.is_active
        await user.save()

        # B. 更新角色 (如果传了 role_ids)
        if user_in.role_ids is not None:
            # 先清空旧角色
            await user.roles.clear()
            # 再添加新角色
            new_roles = await Role.filter(id__in=user_in.role_ids)
            await user.roles.add(*new_roles)

    return await User.get(id=user.id).prefetch_related("roles")


# 4. 删除用户
@router.delete("/{user_id}")
async def delete_user(
        user_id: int,
        current_user: User = Depends(get_current_user)
):
    # 防止自杀 (不能删除自己)
    if current_user.id == user_id:
        raise HTTPException(400, "不能删除当前登录账号")

    user = await User.get_or_none(id=user_id, is_deleted=False)
    if not user:
        raise HTTPException(404, "用户不存在")

    user.is_deleted = True
    # 为了防止唯一键冲突（下次还能创建同名用户），通常有两个做法：
    # 1. 改名：user.username = f"{user.username}_deleted_{int(time.time())}"
    # 2. 不改名：那就不允许创建同名新用户（哪怕旧的删了）。
    # 这里为了简单，我们采用不改名策略（数据库里还占着坑）。
    await user.save()
    return {"message": "删除成功"}


