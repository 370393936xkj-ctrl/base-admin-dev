from fastapi import FastAPI
from tortoise.contrib.fastapi import register_tortoise
from dotenv import load_dotenv
import os
from app.core.config import TORTOISE_ORM, settings
from app.api import auth, user
from app.api import role
from app.api import menu
from app.api import log
from app.api.v1.endpoints import ai  # 新增导入
from app.middleware.logger import LogMiddleware
from fastapi.middleware.cors import CORSMiddleware
from fastapi.exceptions import RequestValidationError  # 【新增】
from starlette.exceptions import HTTPException as StarletteHTTPException  # 【新增】

from app.core.exceptions import (
    http_exception_handler,
    validation_exception_handler,
    global_exception_handler,
)  # 【新增】

# 1. 加载 .env 文件里的配置
load_dotenv()

DB_URL = os.getenv("DB_URL")

app = FastAPI(title="Base Admin API")

# 【新增】注册全局异常处理
app.add_exception_handler(StarletteHTTPException, http_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.add_exception_handler(Exception, global_exception_handler)

# 1. 配置 CORS (跨域资源共享)
# 安全升级：不再使用 ["*"]，而是使用配置文件里的白名单
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.BACKEND_CORS_ORIGINS,  # 从 .env 读取
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_middleware(LogMiddleware)


@app.get("/")
async def root():
    return {"message": "Hello World, Database is connecting..."}


app.include_router(auth.router, prefix="/api/auth", tags=["认证"])
app.include_router(user.router, prefix="/api/users", tags=["用户管理"])
app.include_router(role.router, prefix="/api/roles", tags=["角色管理"])
app.include_router(menu.router, prefix="/api/menus", tags=["菜单管理"])
app.include_router(ai.router, prefix="/ai", tags=["AI Assistant"])
# 【新增】注册 log 路由
app.include_router(log.router, prefix="/api/logs", tags=["日志审计"])
# 2. 注册 Tortoise-ORM (核心步骤)
register_tortoise(
    app,
    config=TORTOISE_ORM,
    # db_url=DB_URL,
    # modules={"models": ["app.models.user"]}, # 暂时还没有模型，先留空
    # generate_schemas=True,  # 开发模式下自动建表
    add_exception_handlers=True,
)
