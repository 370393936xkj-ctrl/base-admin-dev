from fastapi import FastAPI
from tortoise.contrib.fastapi import register_tortoise
from dotenv import load_dotenv
from app.core.config import TORTOISE_ORM, settings
from app.api import auth, user
from app.api import role
from app.api import menu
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


@app.get("/")
async def root():
    return {"message": "Hello World, Database is connecting..."}


app.include_router(auth.router, prefix="/api/auth", tags=["认证"])
app.include_router(user.router, prefix="/api/users", tags=["用户管理"])
app.include_router(role.router, prefix="/api/roles", tags=["角色管理"])
app.include_router(menu.router, prefix="/api/menus", tags=["菜单管理"])

# 2. 注册 Tortoise-ORM
# ⚠️ 重要提示：请确保你的 app.core.config.TORTOISE_ORM 里的 "models" 列表
# 已经包含了你当前需要的模型路径
register_tortoise(
    app,
    config=TORTOISE_ORM,
    add_exception_handlers=True,
)
