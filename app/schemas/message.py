
from pydantic import BaseModel
from typing import Optional


class CustomerMessageRequest(BaseModel):
    message: str
    conversation_id: Optional[str] = None
