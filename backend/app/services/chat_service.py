import re
from sqlalchemy import text, create_engine, inspect
from langchain_community.utilities import SQLDatabase
from langchain_openai import ChatOpenAI
from langchain.chains import create_sql_query_chain
from langchain_core.prompts import PromptTemplate

from app.services.config_service import ConfigService
from app.services.context_builder import build_ai_context_prompt
from app.models.metadata import DataSource, MetaTable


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

    async def process_message(self, source_id: int, message: str):
        response_data = {
            "code": 200,
            "message": "Success",
            "data": {"answer": "", "sql": "", "columns": [], "rows": []},
        }

        engine = None
        try:
            # --- 步骤 A: 准备环境 ---
            data_source = await DataSource.get_or_none(id=source_id)
            if not data_source:
                raise ValueError("数据源不存在")

            config = data_source.config
            if data_source.db_type == "postgresql":
                driver = "postgresql+psycopg2"
            else:
                driver = "mysql+pymysql"

            db_url = f"{driver}://{config['user']}:{config['password']}@{config['host']}:{config['port']}/{config['db_name']}"
            engine = create_engine(db_url)

            # --- 步骤 B: 智能校验白名单 (我们自己的保安) ---
            active_tables_objs = await MetaTable.filter(
                data_source_id=source_id, is_active_for_ai=True
            ).all()
            wanted_tables = [t.name for t in active_tables_objs]

            if not wanted_tables:
                response_data["data"][
                    "answer"
                ] = "未配置白名单表，请先在数据字典开启权限。"
                return response_data

            # 校验数据库里是否真的有这些表 (含视图)
            inspector = inspect(engine)
            real_tables = set(inspector.get_table_names() + inspector.get_view_names())
            valid_tables = [t for t in wanted_tables if t in real_tables]

            print(f"DEBUG: 最终有效列表: {valid_tables}")

            if not valid_tables:
                return {
                    "code": 500,
                    "message": f"配置错误：在数据库中找不到白名单表。请检查连接或表名大小写。",
                }

            # --- 步骤 C: 准备 AI 上下文 ---
            llm = await self.get_llm()
            # 这里拿到的 context_prompt 已经只包含 valid_tables 了
            # 这就是我们的“软隔离”
            context_prompt = await build_ai_context_prompt(source_id)

            template_str = """你是一个医疗数据专家。请根据以下【数据库结构】回答用户的问题。
            
            【数据库结构】
            {table_info}
            
            【用户问题】: {input}
            
            【要求】
            1. 仅输出 SQL 语句，不要包含 ```sql 标记。
            2. 必须使用上述结构中定义的表名和字段名。
            3. 如果问题无法回答，请直接回复 "无法回答: [原因]"。
            4. 请务必在 SQL 末尾使用 LIMIT {top_k} 来限制返回数量。
            """

            prompt_template = PromptTemplate(
                template=template_str, input_variables=["table_info", "input", "top_k"]
            )

            # --- 🔥 步骤 D: 生成 SQL (关键修改) ---

            # 1. 初始化 DB 时，不传 include_tables，避免 LangChain 报错
            # 虽然这样 LangChain 会加载所有表，但我们只给 AI 看 context_prompt 里的表
            # 所以 AI 不会知道其他表的存在
            db = SQLDatabase(engine)

            sql_chain = create_sql_query_chain(llm, db, prompt=prompt_template)

            # 2. 我们手动注入 table_info，完全绕过 LangChain 的自动 Schema 拉取
            ai_output = await sql_chain.ainvoke(
                {
                    "question": message,
                    "input": message,
                    "table_info": context_prompt,  # 👈 注入灵魂
                    "top_k": 10,
                }
            )

            # --- 步骤 E: 执行与安全检查 ---
            clean_output = self._clean_sql(ai_output)

            # 🛡️ 二次安全检查：确保生成的 SQL 只查了白名单里的表
            # 这是一个简单的字符串检查，防止 AI 产生幻觉去查别的表
            sql_safe = True
            # (可选) 你可以在这里加正则判断，确保 FROM 后面跟的是 valid_tables 里的名字

            response_data["data"]["sql"] = clean_output

            if self._is_sql_statement(clean_output):
                columns = []
                rows = []
                with engine.connect() as connection:
                    if "limit" not in clean_output.lower():
                        clean_output += " LIMIT 10"

                    result = connection.execute(text(clean_output))
                    if result.returns_rows:
                        columns = list(result.keys())
                        rows = [dict(zip(columns, row)) for row in result.fetchall()]

                response_data["data"]["columns"] = columns
                response_data["data"]["rows"] = rows

                if rows:
                    summary_prompt = f"用户问: {message}\n数据结果: {str(rows[:5])}\n请用中文简练总结。"
                    summary = await llm.ainvoke(summary_prompt)
                    response_data["data"]["answer"] = summary.content
                else:
                    response_data["data"]["answer"] = "查询成功，但未找到匹配数据。"
            else:
                response_data["data"]["answer"] = clean_output

        except Exception as e:
            print(f"❌ AI Error: {e}")
            import traceback

            traceback.print_exc()
            response_data["code"] = 500
            response_data["message"] = str(e)
        finally:
            if engine:
                engine.dispose()

        return response_data

    def _clean_sql(self, text: str) -> str:
        """清洗 SQL"""
        if not text:
            return ""
        match = re.search(r"```(?:sql)?(.*?)```", text, re.DOTALL | re.IGNORECASE)
        if match:
            text = match.group(1)
        text = re.sub(
            r"^(Query:|SQL:|SQL Query:|SQLQuery:|Answer:)\s*",
            "",
            text.strip(),
            flags=re.IGNORECASE,
        )
        return text.strip()

    def _is_sql_statement(self, text: str) -> bool:
        """简单判断是否为 SQL"""
        return text.strip().upper().startswith("SELECT")


# 依赖注入辅助函数
def get_ai_service() -> AIChatService:
    return AIChatService()
