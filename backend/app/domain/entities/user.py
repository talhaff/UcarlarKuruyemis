from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from uuid import UUID

class User(BaseModel):
    id: UUID
    email: str
    password_hash: str
    first_name: str
    last_name: str
    is_active: bool = True
    created_at: datetime
