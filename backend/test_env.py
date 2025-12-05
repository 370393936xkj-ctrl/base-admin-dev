# test_env.py
try:
    from langchain.chains import create_sql_query_chain

    print("✅ 成功！LangChain 环境正常。")
    print(f"导入的对象: {create_sql_query_chain}")
except ImportError as e:
    print(f"❌ 失败！依然报错: {e}")
except Exception as e:
    print(f"❌ 其他错误: {e}")
