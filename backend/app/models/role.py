from tortoise import fields, models

class Role(models.Model):
    """
    角色表
    """
    id = fields.IntField(pk=True)
    name = fields.CharField(max_length=50, unique=True, description="角色名称，如：管理员")
    slug = fields.CharField(max_length=50, unique=True, description="角色标识，如：admin")
    description = fields.CharField(max_length=200, null=True, description="角色描述")
    created_at = fields.DatetimeField(auto_now_add=True)
    # 【新增】软删除
    is_deleted = fields.BooleanField(default=False, description="是否逻辑删除")
    # 反向关系：一个角色包含哪些用户 (这行代码在数据库层不生成字段，仅用于代码查询)
    # users: fields.ManyToManyRelation["User"]

    # 【新增】多对多关系：一个角色对应多个菜单
    # through="role_menus": 中间表的名字
    menus = fields.ManyToManyField("models.Menu", related_name="roles", through="role_menus")

    class Meta:
        table = "roles"

    def __str__(self):
        return self.name