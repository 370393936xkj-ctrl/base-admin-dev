from tortoise import fields, models


class Menu(models.Model):
    """
    权限/菜单表
    type: 资源类型 (menu=菜单, button=按钮/操作)
    """
    id = fields.IntField(pk=True)
    name = fields.CharField(max_length=50, description="名称")

    # 权限标识 (这是按钮控制的核心！)
    # 菜单如: sys:user
    # 按钮如: sys:user:add, sys:user:delete
    code = fields.CharField(max_length=50, unique=True, description="权限标识")

    # 类型字段：区分是菜单还是按钮
    type = fields.CharField(max_length=10, default="menu", description="类型: menu/button")

    path = fields.CharField(max_length=100, null=True, description="前端路由")
    icon = fields.CharField(max_length=50, null=True, description="图标")
    parent_id = fields.IntField(default=0, description="父ID")

    # 【新增】状态控制字段
    is_active = fields.BooleanField(default=True, description="是否启用")
    # 【新增】逻辑删除字段 (True表示已删除，查不到)
    is_deleted = fields.BooleanField(default=False, description="是否逻辑删除")
    created_at = fields.DatetimeField(auto_now_add=True)

    class Meta:
        table = "menus"

    def __str__(self):
        return self.name