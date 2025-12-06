# app/core/db_manager.py

# ⚠️ 注意：这里必须导入 SQLAlchemy，因为 LangChain 只能用它
from sqlalchemy import create_engine, text
from app.services.config_service import ConfigService


class HISDatabaseManager:
    """
    HIS 数据库连接管理器
    职责：从 Tortoise ORM 读取配置 -> 生成 SQLAlchemy Engine 给 AI 使用
    """

    _engine = None

    @classmethod
    def get_db_url(cls, config: dict) -> str:
        """根据配置字典拼接连接字符串"""
        db_type = config.get("db_type", "mysql").lower()
        user = config.get("db_user")
        password = config.get("db_password")  # 此时已经是解密后的明文
        host = config.get("db_host")
        port = config.get("db_port")
        # Oracle 可能是 service_name，MySQL 是 db_name
        db_name = config.get("service_name") or config.get("db_name")

        if db_type == "mysql":
            return f"mysql+pymysql://{user}:{password}@{host}:{port}/{db_name}"
        elif db_type == "oracle":
            # 兼容 python-oracledb 的新写法
            return f"oracle+oracledb://{user}:{password}@{host}:{port}/?service_name={db_name}"
        elif db_type == "postgresql":
            return f"postgresql://{user}:{password}@{host}:{port}/{db_name}"
        else:
            raise ValueError(f"不支持的数据库类型: {db_type}")

    @classmethod
    async def get_engine(cls):
        """
        核心方法：供 LangChain 使用
        """
        # 1. 如果单例存在，直接返回
        if cls._engine:
            return cls._engine

        # 2. 关键点：使用 Tortoise ORM 的 Service 读取配置
        # (await ConfigService... 是异步的，这里完美兼容)
        config = await ConfigService.get_config_dict("his_db")

        # 🟢 在这里加一行打印，看看真相！
        print(f"🕵️‍♂️ DEBUG: Host={config.get('db_host')}, Port={config.get('db_port')}")

        if not config.get("db_host"):
            raise ValueError("HIS数据库尚未配置，请先在系统设置中配置")

        # 3. 创建 SQLAlchemy Engine (AI 专用)
        db_url = cls.get_db_url(config)

        # pool_pre_ping=True 能自动处理数据库断连问题
        cls._engine = create_engine(db_url, pool_pre_ping=True, pool_size=5)
        return cls._engine

    @classmethod
    async def test_connection(cls, config: dict) -> bool:
        """
        测试连接 (用于前端'测试连接'按钮)
        """
        temp_engine = None
        try:
            url = cls.get_db_url(config)
            # 临时创建一个 SQLAlchemy 引擎来测试连通性
            temp_engine = create_engine(url)
            with temp_engine.connect() as conn:
                # Oracle 和 MySQL 的测试语句略有不同
                sql = (
                    "SELECT 1 FROM DUAL"
                    if config.get("db_type") == "oracle"
                    else "SELECT 1"
                )
                conn.execute(text(sql))
            return True
        except Exception as e:
            # 打印错误方便调试
            print(f"Connection Failed: {e}")
            raise e
        finally:
            if temp_engine:
                temp_engine.dispose()
