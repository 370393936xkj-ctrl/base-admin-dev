from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from app.models.user import User
from app.core.security import verify_password, create_access_token
from app.schemas.token import Token

# 1. 实例化路由对象
# 这是一个“排插”，所有的认证相关接口都插在这里，最后再统一接到 main.py 的“总电闸”上
router = APIRouter()


# 2. 定义 POST 请求接口
# @router.post: 告诉 FastAPI 这是一个处理 POST 请求的装饰器
# "/login": 接口的 URL 路径
# response_model=Token: 数据契约。告诉 FastAPI，这个函数必须返回符合 Token 模型格式的数据（包含 access_token 和 token_type）
@router.post("/login", response_model=Token)
async def login_for_access_token(
        # 3. 依赖注入 (Dependency Injection)
        # form_data: 变量名
        # OAuth2PasswordRequestForm: FastAPI 内置的表单类，会自动从请求中提取 username 和 password 字段
        # = Depends(): 魔法时刻。告诉 FastAPI 自动去解析请求体，把数据灌入 form_data 变量里
        form_data: OAuth2PasswordRequestForm = Depends()
):
    """
    用户登录接口逻辑：
    1. 接收用户名密码(同时过滤掉已删除的)
    2. 查库校验
    3. 返回 Token
    """

    # 4. 异步查询数据库
    # await: 关键语法。因为查库是 I/O 操作，需要时间。
    # await 表示“程序在这里暂停一下，去查数据库，查到了再继续往下走，期间可以去处理别的请求”。
    # User.get_or_none: Tortoise-ORM 的方法，找得到返回 User 对象，找不到返回 None
    user = await User.get_or_none(username=form_data.username, is_deleted=False)

    # 5. 逻辑校验
    # not user: 用户不存在
    # not verify_password(...): 密码校验不通过（将输入的明文密码和数据库里的哈希值做比对）
    if not user or not verify_password(form_data.password, user.password_hash):
        # 6. 抛出异常
        # raise: 中断程序运行
        # HTTPException: 发送一个标准的 HTTP 错误响应给前端
        # 401: 代表“未授权”，通常用于登录失败
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="用户名或密码错误",  # 返回给前端的错误提示文字
            headers={"WWW-Authenticate": "Bearer"},
        )

     # 3. 【新增】检查是否被禁用
    if not user.is_active:
        raise HTTPException(
        status_code=status.HTTP_403_FORBIDDEN,
        detail="该账号已被冻结，请联系管理员",
    )

    # 7. 生成 Token
    # create_access_token: 调用我们在 security.py 里写的工具函数
    # sub (subject): JWT 标准字段，通常用来放用户的唯一标识（这里放了用户名）
    access_token = create_access_token(data={"sub": user.username})

    # 8. 返回结果
    # 返回一个字典，FastAPI 会自动把它转换成 JSON 格式
    # 必须包含 access_token 和 token_type，否则会报错（因为第2步定义了 response_model=Token）
    return {"access_token": access_token, "token_type": "bearer"}