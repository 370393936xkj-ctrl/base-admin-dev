import re
from functools import lru_cache
from langchain_community.utilities import SQLDatabase
from langchain_openai import ChatOpenAI
from langchain.chains import create_sql_query_chain
from app.core.config import settings
from sqlalchemy import text  # 需要导入这个


class AIChatService:
    def __init__(self):
        # 1. 初始化数据库连接
        # 使用 settings.AI_DB_URL (确保是 mysql+pymysql://...)
        try:
            self.db = SQLDatabase.from_uri(settings.AI_DB_URL)
            print(f"✅ AI Service 连接数据库成功: {settings.AI_DB_URL}")
        except Exception as e:
            print(f"❌ 数据库连接失败: {e}")
            raise e

        # 2. 初始化 LLM (大模型)
        # 这里假设你用的是 OpenAI 格式的接口 (如 GPT-3.5/4, DeepSeek, Moonshot 等)
        # 如果是 DeepSeek，记得在 .env 设置 OPENAI_API_BASE
        self.llm = ChatOpenAI(
            temperature=0,  # 设置为 0 让 SQL 生成更稳定
            model="gpt-3.5-turbo",  # 或者你的模型名称
            verbose=True,
        )

        # 3. 创建 SQL 生成链 (只负责写 SQL，不负责执行)
        self.sql_chain = create_sql_query_chain(self.llm, self.db)

    def process_message(self, message: str):
        response_data = {
            "code": 200,
            "message": "Success",
            "data": {"sql": "", "columns": [], "rows": []},
        }

        try:
            # 1. 生成 SQL
            raw_sql = self.sql_chain.invoke({"question": message})
            clean_sql = self._clean_sql(raw_sql)
            response_data["data"]["sql"] = clean_sql

            if not clean_sql.upper().startswith("SELECT"):
                response_data["code"] = 400
                response_data["message"] = "AI 未生成查询语句: " + clean_sql
                return response_data

            # 2. 执行 SQL (改用 SQLAlchemy 引擎直接执行，获取更详细的数据)
            # self.db._engine 是 LangChain SQLDatabase 里的 SQLAlchemy engine 对象
            with self.db._engine.connect() as connection:
                result = connection.execute(text(clean_sql))

                # 获取列名 (Table Header)
                columns = list(result.keys())

                # 获取数据行 (Table Rows)，转为字典列表
                # 例如: [{"dept_name": "心内科", "count": 2}, ...]
                rows = [dict(zip(columns, row)) for row in result.fetchall()]

            response_data["data"]["columns"] = columns
            response_data["data"]["rows"] = rows

        except Exception as e:
            print(f"Error: {e}")
            response_data["code"] = 500
            response_data["message"] = str(e)

        return response_data

    def _clean_sql(self, text: str) -> str:
        """
        辅助函数：清洗 AI 生成的文本，提取纯净的 SQL
        """
        if not text:
            return ""

        # 1. 去除 Markdown 代码块 (例如 ```sql ... ```)
        # 使用正则查找 ``` 包裹的内容
        match = re.search(r"```(?:sql)?(.*?)```", text, re.DOTALL | re.IGNORECASE)
        if match:
            text = match.group(1)

        # 2. 去除可能的前缀 (例如 "Query:", "SQL:")
        text = re.sub(
            r"^(Query:|SQL:|SQL Query:)\s*", "", text.strip(), flags=re.IGNORECASE
        )

        # 3. 去除多余的空白字符
        return text.strip()


# --- 依赖注入部分 ---


@lru_cache()
def get_ai_service() -> AIChatService:
    # 确保单例，避免重复连接数据库
    return AIChatService()
