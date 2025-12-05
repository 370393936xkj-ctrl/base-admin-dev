from tortoise import fields, models


class OperationLog(models.Model):
    """
    操作日志表
    """
    id = fields.IntField(pk=True)
    username = fields.CharField(max_length=50, null=True, description="操作人用户名")
    user_id = fields.IntField(null=True, description="操作人ID")

    ip_address = fields.CharField(max_length=50, null=True, description="IP地址")
    method = fields.CharField(max_length=10, description="请求方法: GET/POST...")
    path = fields.CharField(max_length=200, description="请求路径")
    status_code = fields.IntField(description="响应状态码")

    # 记录详细耗时（毫秒）
    process_time = fields.FloatField(null=True, description="处理耗时(ms)")

    # 简要描述 (比如：创建用户) - 这个后面我们会通过代码自动映射
    description = fields.CharField(max_length=255, null=True)

    created_at = fields.DatetimeField(auto_now_add=True)

    class Meta:
        table = "operation_logs"
        ordering = ["-created_at"]  # 默认倒序，最新的在前面