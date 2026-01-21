from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class ProjectOut(BaseModel):
    name: str
    path: str
    last_scanned: datetime

class DocRunOut(BaseModel):
    project_path: str
    date: str
    status: str
    created_at: datetime

class LogOut(BaseModel):
    level: str
    message: str
    timestamp: datetime
    meta: dict
