from pydantic import BaseModel
from typing import Optional, Dict, Any

class TenantCreate(BaseModel):
    name: str
    phone_number_id: str
    phone_number: Optional[str]
    access_token: str

class MessageIn(BaseModel):
    from_number: str
    body: Optional[str]
    metadata: Optional[Dict[str, Any]] = None
