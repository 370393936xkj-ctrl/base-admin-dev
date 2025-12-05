from pydantic import BaseModel

class Token(BaseModel):
    access_token: str   # 访问令牌
    token_type: str     # 令牌类型 (通常是 bearer)

class TokenData(BaseModel):
    username: str | None = None