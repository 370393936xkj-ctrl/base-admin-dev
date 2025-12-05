import time
import re  # 【新增】引入正则，用来匹配带ID的路径
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.types import ASGIApp
from jose import jwt
from app.core.config import settings
from app.models.log import OperationLog
from app.models.user import User

# --- 1. 定义业务动作映射表 ---
# 格式：(请求方法, 路径模式): "中文描述"
# 路径模式可以是固定字符串，也可以是正则前缀
API_DESC_MAP = {
    # 认证
    ("POST", "/api/auth/login"): "用户登录",

    # 用户管理
    ("GET", "/api/users/"): "查看用户列表",
    ("POST", "/api/users/"): "新增用户",
    ("GET", "/api/users/me/permissions"): "获取个人权限",

    # 角色管理
    ("GET", "/api/roles/"): "查看角色列表",
    ("POST", "/api/roles/"): "新增角色",

    # 菜单管理
    ("GET", "/api/menus/"): "查看菜单列表",
    ("POST", "/api/menus/"): "新增菜单",
}


# --- 2. 定义动态路径匹配规则 ---
# 对于 /api/users/123 这种带 ID 的，我们用正则或前缀匹配
def get_action_description(method: str, path: str) -> str:
    # A. 优先尝试精确匹配
    if (method, path) in API_DESC_MAP:
        return API_DESC_MAP[(method, path)]

    # B. 模糊匹配 (处理带 ID 的路径)

    # 用户相关
    if path.startswith("/api/users/"):
        if method == "PUT": return "更新用户"
        if method == "DELETE": return "删除用户"

    # 角色相关
    if path.startswith("/api/roles/"):
        if method == "PUT": return "更新角色"
        if method == "DELETE": return "删除角色"
        if method == "GET" and "/menus" in path: return "获取角色权限"  # /api/roles/1/menus

    # 菜单相关
    if path.startswith("/api/menus/"):
        if method == "PUT": return "更新菜单"
        if method == "DELETE": return "删除菜单"

    return "未知操作"  # 没匹配上的


# --- 中间件主体 ---
class LogMiddleware(BaseHTTPMiddleware):
    def __init__(self, app: ASGIApp):
        super().__init__(app)

    async def dispatch(self, request: Request, call_next):
        start_time = time.time()

        try:
            response = await call_next(request)
            status_code = response.status_code
        except Exception as e:
            status_code = 500
            raise e
        finally:
            process_time = (time.time() - start_time) * 1000

            # 解析用户
            username = "Anonymous"
            user_id = None
            auth_header = request.headers.get("Authorization")
            if auth_header and auth_header.startswith("Bearer "):
                token = auth_header.split(" ")[1]
                try:
                    # 【修改】使用 settings
                    payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
                    username = payload.get("sub")
                    if username:
                        user = await User.get_or_none(username=username)
                        if user:
                            user_id = user.id
                except:
                    pass

            # 过滤静态资源
            url_path = request.url.path
            if request.method != "OPTIONS" and not url_path.startswith(("/docs", "/openapi")):

                # 【新增】获取中文描述
                description = get_action_description(request.method, url_path)

                try:
                    await OperationLog.create(
                        username=username,
                        user_id=user_id,
                        ip_address=request.client.host,
                        method=request.method,
                        path=url_path,
                        status_code=status_code,
                        process_time=process_time,
                        description=description  # 【新增】写入描述
                    )
                except Exception as log_error:
                    print(f"❌ 日志写入失败: {log_error}")

        return response