from pydantic import BaseModel

class Permission(BaseModel):
    id: str
    resource: str
    action: str
    path: str
