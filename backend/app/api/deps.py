from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
# 【修改】不再从 security 导入变量，而是导入 settings
from app.core.config import settings
from app.models.user import User

# 1. 定义 Token 的来源
# 这告诉 FastAPI：去请求头的 "Authorization: Bearer ..." 里面找 Token
# tokenUrl 只是为了让 Swagger 文档知道去哪里登录
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login")


async def get_current_user(token: str = Depends(oauth2_scheme)):
    """
    这是一个依赖注入函数。
    作用：解析 Token -> 拿到用户名 -> 去数据库查用户 -> 返回用户对象
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="无法验证凭证",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:
        # 2. 解密 Token
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception

    # 3. 查数据库
    user = await User.get_or_none(username=username, is_deleted=False)
    if user is None:
        raise credentials_exception

    # 【新增】双重保险：检查禁用状态
    if not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="账号已冻结",
            )
    return user


