from fastapi import Depends, Request
from app.middleware.authorization import authorize
from app.api.dependencies import get_current_user

def permission_required(permission: str):
    async def checker(
        request: Request,
        user: dict = Depends(get_current_user)
    ):
        await authorize(request, user, permission)
        return user
    return checker
