from pydantic import BaseModel
from typing import Dict, List

class Notification(BaseModel):
    event: str
    channels: List[str]
    payload: Dict
