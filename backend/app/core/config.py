from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List


class Settings(BaseSettings):
    # 1. 定义配置项 (自动从环境变量或 .env 读取)
    # 变量名不区分大小写，例如 DB_URL 会自动匹配环境变量里的 DB_URL

    # 数据库
    DB_URL: str

    # --- 👇 必须加上这一行 👇 ---
    AI_DB_URL: str
    # -------------------------

    # 安全
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # CORS (允许的来源列表)
    BACKEND_CORS_ORIGINS: List[str] = []

    # 2. 配置读取规则
    model_config = SettingsConfigDict(
        env_file=".env",  # 指定读取的文件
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
                "app.models.log",
                "app.models.sys_config",
                "app.models.metadata",  # 【新增】元数据相关模型
            ],
            "default_connection": "default",
        }
    },
}
