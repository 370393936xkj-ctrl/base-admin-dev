import re
from sqlalchemy import text
from langchain_community.utilities import SQLDatabase
from langchain_openai import ChatOpenAI
from langchain.chains import create_sql_query_chain
from app.core.db_manager import HISDatabaseManager
from app.services.config_service import ConfigService


class AIChatService:

    @classmethod
    async def get_llm(cls):
        """动态获取 LLM 配置"""
        llm_config = await ConfigService.get_config_dict("llm_setting")
        api_key = llm_config.get("api_key")
        base_url = llm_config.get("base_url")
        model_name = llm_config.get("model_name")

        if not api_key:
            raise ValueError("AI尚未配置，请先在后台设置 API Key")

        return ChatOpenAI(
            temperature=0,
            model=model_name,
            openai_api_key=api_key,
            openai_api_base=base_url,
        )

    async def process_message(self, message: str):
        response_data = {
            "code": 200,
            "message": "Success",
            "data": {"answer": "", "sql": "", "columns": [], "rows": []},
        }

        try:
            engine = await HISDatabaseManager.get_engine()
            db = SQLDatabase(engine)
            llm = await self.get_llm()

            # 1. 生成初步回复 (可能是 SQL，也可能是"找不到表"的解释)
            sql_chain = create_sql_query_chain(llm, db)
            ai_output = await sql_chain.ainvoke({"question": message})

            # 2. 清洗数据 (去掉 SQLQuery: 等前缀)
            clean_output = self._clean_sql(ai_output)
            response_data["data"]["sql"] = clean_output  # 存入原始回复供前端调试

            # 3. 【核心逻辑升级】判断是 SQL 还是普通对话
            if self._is_sql_statement(clean_output):
                # --- 是 SQL，执行查询 ---
                columns = []
                rows = []
                with engine.connect() as connection:
                    result = connection.execute(text(clean_output))
                    if result.returns_rows:
                        columns = list(result.keys())
                        rows = [dict(zip(columns, row)) for row in result.fetchall()]

                response_data["data"]["columns"] = columns
                response_data["data"]["rows"] = rows

                # 让 AI 总结数据
                if rows:
                    summary_prompt = f"用户问: {message}\nSQL结果: {str(rows[:5])}\n请用中文简练回答。"
                    summary = await llm.ainvoke(summary_prompt)
                    response_data["data"]["answer"] = summary.content
                else:
                    response_data["data"]["answer"] = "查询成功，但没有查到任何数据。"

            else:
                # --- 不是 SQL (AI 在解释原因) ---
                # 🌟 修复点：不再报错，直接把 AI 的解释展示给用户
                # 比如：AI 说 "There is no table about doctors."
                response_data["data"]["answer"] = clean_output
                # 把 columns/rows 留空，前端就不会渲染空表格，只显示文字气泡

        except Exception as e:
            print(f"❌ AI Error: {e}")
            response_data["code"] = 500
            response_data["message"] = f"处理失败: {str(e)}"

        return response_data

    def _clean_sql(self, text: str) -> str:
        """强力清洗正则"""
        if not text:
            return ""
        # 去掉 markdown
        match = re.search(r"```(?:sql)?(.*?)```", text, re.DOTALL | re.IGNORECASE)
        if match:
            text = match.group(1)
        # 去掉各种前缀 (SQLQuery:, Answer:, etc.)
        text = re.sub(
            r"^(Query:|SQL:|SQL Query:|SQLQuery:|Answer:)\s*",
            "",
            text.strip(),
            flags=re.IGNORECASE,
        )
        return text.strip()

    def _is_sql_statement(self, text: str) -> bool:
        """判断是否是合法的 SELECT 语句"""
        # 简单判断：必须以 SELECT 开头 (忽略大小写)
        return text.upper().startswith("SELECT")


# 依赖注入函数
def get_ai_service() -> AIChatService:
    return AIChatService()
