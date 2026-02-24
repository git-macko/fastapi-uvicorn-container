# app/models.py
from datetime import datetime
from typing import Dict, Optional
from pydantic import BaseModel, Field

class Event(BaseModel):
    type: str = Field(..., min_length=1)
    user: Optional[str]
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    metadata: Dict[str, str] = Field(default_factory=dict)