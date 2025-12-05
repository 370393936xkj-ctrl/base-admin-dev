from tortoise import Tortoise, run_async
from app.core.config import TORTOISE_ORM
from app.models.user import User
from app.models.role import Role
from app.models.menu import Menu
from app.core.security import get_password_hash


async def init():
    # 1. 连接数据库
    await Tortoise.init(config=TORTOISE_ORM)
    print("🚀 开始全量初始化...")

    # --- 1. 造角色 ---
    admin_role, _ = await Role.get_or_create(
        slug="admin",
        defaults={"name": "超级管理员", "description": "拥有所有权限"}
    )
    user_role, _ = await Role.get_or_create(
        slug="user",
        defaults={"name": "普通用户", "description": "仅拥有基础权限"}
    )
    print("✅ 角色数据准备就绪")

    # --- 2. 造人 (创建管理员用户) ---
    username = "admin"
    user = await User.get_or_none(username=username)
    if not user:
        user = await User.create(
            username=username,
            password_hash=get_password_hash("123456")
        )
        print(f"✅ 创建管理员用户: {username}")
    else:
        print(f"ℹ️ 管理员用户已存在")

    # 关联用户和角色
    if not await user.roles.filter(slug="admin").exists():
        await user.roles.add(admin_role)
        print(f"✅ 已赋予 {username} -> [超级管理员] 权限")

    # --- 3. 造菜单与权限 (完整版) ---

    # A. 顶级菜单：控制台
    dashboard, _ = await Menu.get_or_create(
        code="dashboard",
        defaults={
            "name": "控制台",
            "type": "menu",
            "path": "/dashboard",
            "icon": "Menu",
            "parent_id": 0
        }
    )

    # B. 顶级菜单：用户管理
    user_menu, _ = await Menu.get_or_create(
        code="sys:user",
        defaults={
            "name": "用户管理",
            "type": "menu",
            "path": "/users",
            "icon": "User",
            "parent_id": 0
        }
    )
    await Menu.get_or_create(code="sys:user:add",
                             defaults={"name": "新增用户", "type": "button", "parent_id": user_menu.id})
    await Menu.get_or_create(code="sys:user:delete",
                             defaults={"name": "删除用户", "type": "button", "parent_id": user_menu.id})
    await Menu.get_or_create(code="sys:user:edit",
                             defaults={"name": "编辑用户", "type": "button", "parent_id": user_menu.id})

    # C. 顶级菜单：角色管理
    role_menu, _ = await Menu.get_or_create(
        code="sys:role",
        defaults={
            "name": "角色管理",
            "type": "menu",
            "path": "/roles",
            "icon": "Stamp",
            "parent_id": 0
        }
    )
    await Menu.get_or_create(code="sys:role:add",
                             defaults={"name": "新增角色", "type": "button", "parent_id": role_menu.id})
    await Menu.get_or_create(code="sys:role:delete",
                             defaults={"name": "删除角色", "type": "button", "parent_id": role_menu.id})
    await Menu.get_or_create(code="sys:role:edit",
                             defaults={"name": "编辑角色", "type": "button", "parent_id": role_menu.id})

    # D. 【新增】顶级菜单：菜单管理
    # 这就是你需要的“自举”逻辑，让系统能管理系统自己
    menu_menu, _ = await Menu.get_or_create(
        code="sys:menu",
        defaults={
            "name": "菜单管理",
            "type": "menu",
            "path": "/menus",
            "icon": "List",  # 前端 Menu/Index.vue 里记得虽然没显式引入，但 Element Plus 图标通常是全局注册或自动引入的
            "parent_id": 0
        }
    )
    await Menu.get_or_create(code="sys:menu:add",
                             defaults={"name": "新增菜单", "type": "button", "parent_id": menu_menu.id})
    await Menu.get_or_create(code="sys:menu:delete",
                             defaults={"name": "删除菜单", "type": "button", "parent_id": menu_menu.id})
    await Menu.get_or_create(code="sys:menu:edit",
                             defaults={"name": "编辑菜单", "type": "button", "parent_id": menu_menu.id})

    print("✅ 所有菜单与按钮数据创建完成")

    # --- 4. 授权 (把库里所有的菜单和按钮都给 Admin) ---
    all_menus = await Menu.all()

    # 暴力清空旧权限，重新赋值
    await admin_role.menus.clear()
    await admin_role.menus.add(*all_menus)
    print(f"✅ 已将 {len(all_menus)} 个权限赋予 [超级管理员]")

    print("🎉 所有初始化工作已完成！")


if __name__ == "__main__":
    run_async(init())