from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List
from pathlib import Path
import json


class Settings(BaseSettings):
    # 1. 定义配置项 (自动从环境变量或 .env 读取)
    # 变量名不区分大小写，例如 DB_URL 会自动匹配环境变量里的 DB_URL

    # 数据库
    DB_URL: str

    # 安全
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # CORS (允许的来源列表)
    # - 支持 .env 里配置为 JSON 数组字符串：["http://localhost:5173", ...]
    # - 也支持逗号分隔字符串：http://localhost:5173,http://127.0.0.1:5173
    # - 默认放开本地常用 Vite 端口，保证“拉下来就能跑”
    BACKEND_CORS_ORIGINS: List[str] = [
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:5174",
        "http://127.0.0.1:5174",
    ]

    @field_validator("BACKEND_CORS_ORIGINS", mode="before")
    @classmethod
    def _parse_cors_origins(cls, v):
        local_defaults = [
            "http://localhost:5173",
            "http://127.0.0.1:5173",
            "http://localhost:5174",
            "http://127.0.0.1:5174",
        ]
        if v is None or v == "":
            return local_defaults
        if isinstance(v, list):
            # 合并默认本地来源，避免只配了 localhost 导致 127.0.0.1 被拦
            merged = list(dict.fromkeys([*v, *local_defaults]))
            return merged
        if isinstance(v, str):
            s = v.strip()
            # JSON 数组
            if s.startswith("["):
                try:
                    parsed = json.loads(s)
                    if isinstance(parsed, list):
                        return list(dict.fromkeys([*parsed, *local_defaults]))
                except Exception:
                    pass
            # 逗号分隔
            parsed = [item.strip() for item in s.split(",") if item.strip()]
            return list(dict.fromkeys([*parsed, *local_defaults]))
        return v

    # 2. 配置读取规则
    model_config = SettingsConfigDict(
        # 固定从 backend/.env 读取，避免从不同工作目录启动导致找不到 .env
        env_file=str(Path(__file__).resolve().parents[2] / ".env"),
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore",  # 忽略多余的配置项
    )


# 3. 实例化配置对象 (单例模式)
settings = Settings()

# 4. 导出 Tortoise 配置字典 (为了兼容 Aerich 和 register_tortoise)
TORTOISE_ORM = {
    "connections": {"default": settings.DB_URL},
    "apps": {
        "models": {
            "models": [
                "aerich.models",
                "app.models.user",
                "app.models.role",
                "app.models.menu",
            ],
            "default_connection": "default",
        }
    },
}
