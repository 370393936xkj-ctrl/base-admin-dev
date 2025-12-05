from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional

class LogOut(BaseModel):
    id: int
    username: Optional[str] = None
    ip_address: Optional[str] = None
    method: str
    path: str
    status_code: int
    process_time: Optional[float] = None
    description: Optional[str] = None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)