from fastapi import APIRouter, Depends
from typing import List
from app.models.log import OperationLog
from app.schemas.log import LogOut
from app.api.deps import get_current_user
from app.models.user import User

router = APIRouter()

# 获取日志列表 (倒序排列，最新的在前面)
@router.get("/", response_model=List[LogOut])
async def read_logs(
    skip: int = 0,
    limit: int = 50, # 默认只查前50条，避免数据量太大卡顿
    current_user: User = Depends(get_current_user)
):
    # 按照创建时间倒序 (desc)
    return await OperationLog.all().offset(skip).limit(limit).order_by("-created_at")