from fastapi import Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException


# 1. 处理业务异常 (HTTPException)
async def http_exception_handler(request: Request, exc: StarletteHTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "code": exc.status_code,
            "message": exc.detail,  # 保持 FastAPI 原有的 detail 字段语义
            "data": None
        }
    )


# 2. 处理参数校验异常 (RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    # 把 Pydantic 复杂的错误列表拼接成一句人话
    # 例如：username: field required; password: 长度至少6位
    error_msg = "; ".join([f"{e['loc'][-1]}: {e['msg']}" for e in exc.errors()])

    return JSONResponse(
        status_code=422,
        content={
            "code": 422,
            "message": f"参数校验失败: {error_msg}",
            "data": exc.errors()  # 保留原始错误数据供调试
        }
    )


# 3. (可选) 处理所有未知异常 (500)
async def global_exception_handler(request: Request, exc: Exception):
    print(f"❌ 全局未知异常: {exc}")  # 打印到后台控制台
    return JSONResponse(
        status_code=500,
        content={
            "code": 500,
            "message": "服务器内部错误，请联系管理员",
            "data": None  # 生产环境建议设为 None，防止泄露堆栈
            # "data": str(exc)  # 生产环境建议设为 None，防止泄露堆栈
        }
    )