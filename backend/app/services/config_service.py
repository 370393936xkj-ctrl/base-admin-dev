# app/services/config_service.py
import os
from typing import Dict, Any
from app.models.sys_config import SysConfig
from app.utils.encryption import encrypt_value, decrypt_value


class ConfigService:

    @classmethod
    async def get_config_dict(cls, group: str) -> Dict[str, Any]:
        """
        获取指定分组的所有配置，并自动解密敏感字段。
        返回格式: {'db_host': '127.0.0.1', 'password': '真实密码'}
        """
        configs = await SysConfig.filter(group=group, is_active=True).all()
        result = {}
        for conf in configs:
            val = conf.value
            # 如果是敏感字段且有值，进行解密
            if conf.is_sensitive and val:
                val = decrypt_value(val)
            result[conf.key] = val
        return result

    @classmethod
    async def set_config(
        cls,
        group: str,
        key: str,
        value: str,
        is_sensitive: bool = False,
        description: str = None,
        overwrite: bool = True,
    ):
        """
        保存配置
        :param overwrite: True=强制更新(前端保存时用); False=仅不存在时创建(启动初始化时用)
        """
        # 1. 如果是初始化模式(overwrite=False)，且配置已存在，则直接跳过，防止覆盖用户在界面做的修改
        if not overwrite:
            exists = await SysConfig.filter(group=group, key=key).exists()
            if exists:
                return

        # 2. 处理加密
        final_value = value
        if is_sensitive and value:
            final_value = encrypt_value(value)

        # 3. 更新或创建
        await SysConfig.update_or_create(
            group=group,
            key=key,
            defaults={
                "value": final_value,
                "is_sensitive": is_sensitive,
                "description": description,
                "is_active": True,
            },
        )

    @classmethod
    async def init_default_settings(cls):
        """
        初始化默认数据 (每次启动调用)
        策略：优先读取 .env 里的旧值作为初始默认值。
        注意：overwrite=False，所以一旦数据库里有了，.env 里的值就会被忽略，以数据库为准。
        """
        print("⚙️ Initializing system configurations...")

        # ==========================
        # 1. 初始化 AI 配置 (LLM)
        # ==========================

        # 尝试从环境变量获取 Key，方便从旧版平滑迁移
        env_openai_key = os.getenv("OPENAI_API_KEY", "")
        env_base_url = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")
        env_model = os.getenv("MODEL_NAME", "gpt-3.5-turbo")

        await cls.set_config(
            "llm_setting",
            "provider",
            "openai",
            description="服务提供商",
            overwrite=False,
        )
        await cls.set_config(
            "llm_setting",
            "api_key",
            env_openai_key,
            is_sensitive=True,
            description="API Key",
            overwrite=False,
        )
        await cls.set_config(
            "llm_setting",
            "base_url",
            env_base_url,
            description="API Base URL",
            overwrite=False,
        )
        await cls.set_config(
            "llm_setting",
            "model_name",
            env_model,
            description="模型名称",
            overwrite=False,
        )

        # ==========================
        # 2. 初始化 HIS 数据库配置
        # ==========================

        # 如果你 .env 里没有这些变量也没关系，默认值会生效
        # 这些默认值是给用户看的示例
        await cls.set_config(
            "his_db",
            "db_type",
            os.getenv("HIS_DB_TYPE", "mysql"),
            description="数据库类型",
            overwrite=False,
        )
        await cls.set_config(
            "his_db",
            "db_host",
            os.getenv("HIS_DB_HOST", "127.0.0.1"),
            description="主机地址",
            overwrite=False,
        )
        await cls.set_config(
            "his_db",
            "db_port",
            os.getenv("HIS_DB_PORT", "3306"),
            description="端口",
            overwrite=False,
        )
        await cls.set_config(
            "his_db",
            "db_user",
            os.getenv("HIS_DB_USER", "root"),
            description="用户名",
            overwrite=False,
        )
        await cls.set_config(
            "his_db",
            "service_name",
            os.getenv("HIS_DB_NAME", "his_db"),
            description="库名/ServiceName",
            overwrite=False,
        )

        # 密码通常为空，等待用户在后台填写
        await cls.set_config(
            "his_db",
            "db_password",
            "",
            is_sensitive=True,
            description="密码",
            overwrite=False,
        )

        print("✅ System configurations checked.")
