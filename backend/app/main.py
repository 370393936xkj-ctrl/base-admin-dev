from fastapi import FastAPI
from tortoise.contrib.fastapi import register_tortoise
from dotenv import load_dotenv
import os
from app.core.config import TORTOISE_ORM, settings
from app.api import auth, user
from app.api import role
from app.api import menu
from app.api import log
from app.api import database_schema_scan
from app.api.v1.endpoints import ai
from app.api.v1.endpoints import config
from app.services.config_service import ConfigService  # 【新增 1】导入配置服务
from app.middleware.logger import LogMiddleware
from fastapi.middleware.cors import CORSMiddleware
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.core.exceptions import (
    http_exception_handler,
    validation_exception_handler,
    global_exception_handler,
)

# 1. 加载 .env 文件里的配置
load_dotenv()

DB_URL = os.getenv("DB_URL")

app = FastAPI(title="Base Admin API")

# 注册全局异常处理
app.add_exception_handler(StarletteHTTPException, http_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.add_exception_handler(Exception, global_exception_handler)

# 配置 CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.BACKEND_CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_middleware(LogMiddleware)


# 【新增 2】启动事件：初始化系统默认配置
# 这里的逻辑是：每次重启服务，都会检查 sys_config 表是否为空，如果为空则填入默认值
@app.on_event("startup")
async def startup_event():
    try:
        print("🌟 System Starting: Checking default settings...")
        await ConfigService.init_default_settings()
        print("✅ Default settings checked/initialized!")
    except Exception as e:
        # 即使初始化失败也不要阻断服务启动，打印错误即可
        print(f"⚠️ Warning: Failed to initialize default settings: {e}")


@app.get("/")
async def root():
    return {"message": "Hello World, Database is connecting..."}


app.include_router(auth.router, prefix="/api/auth", tags=["认证"])
app.include_router(user.router, prefix="/api/users", tags=["用户管理"])
app.include_router(role.router, prefix="/api/roles", tags=["角色管理"])
app.include_router(menu.router, prefix="/api/menus", tags=["菜单管理"])
app.include_router(ai.router, prefix="/ai", tags=["AI Assistant"])
app.include_router(config.router, prefix="/api/config", tags=["System Config"])
app.include_router(log.router, prefix="/api/logs", tags=["日志审计"])
app.include_router(
    database_schema_scan.router, prefix="/api/db-scan", tags=["Database Scanner"]
)

# 2. 注册 Tortoise-ORM
# ⚠️ 重要提示：请确保你的 app.core.config.TORTOISE_ORM 里的 "models" 列表
# 已经包含了 "app.models.sys_config"，否则下面的 register_tortoise 无法创建新表
register_tortoise(
    app,
    config=TORTOISE_ORM,
    add_exception_handlers=True,
)
