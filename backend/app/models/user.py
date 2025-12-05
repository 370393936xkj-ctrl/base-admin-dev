from tortoise import fields, models


class User(models.Model):
    # 主键 ID，自动增长
    id = fields.IntField(pk=True)
    # 用户名，长度50，必须唯一
    username = fields.CharField(max_length=50, unique=True)
    # 密码（加密后的字符串），长度128
    password_hash = fields.CharField(max_length=128)
    # 创建时间，自动记录当前时间

    # 【新增】状态与软删除
    is_active = fields.BooleanField(default=True, description="是否启用")
    is_deleted = fields.BooleanField(default=False, description="是否逻辑删除")

    created_at = fields.DatetimeField(auto_now_add=True)

    # 【新增】多对多关系：一个用户可以有多个角色
    # related_name="users": 这样通过 Role.users 就能查到这个角色下有哪些人
    # through="user_roles": 告诉数据库，中间表的表名叫做 user_roles
    roles = fields.ManyToManyField("models.Role", related_name="users", through="user_roles")

    class Meta:
        table = "users"  # 数据库里的表名叫做 users

    def __str__(self):
        return self.username