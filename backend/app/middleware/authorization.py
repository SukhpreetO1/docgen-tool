from fastapi import Request, HTTPException
from app.core.permission_engine import has_permission
from app.services.log_service import log
from app.services.audit_service import audit

async def authorize(request: Request, user: dict, permission: str):
    try:
        if not has_permission(user, permission):
            log("error", "Unauthorized access", {
                "user": str(user["_id"]),
                "permission": permission,
                "path": request.url.path
            })
            raise HTTPException(status_code=403, detail="Access denied")
    except Exception:
        audit(
            event="RATE_LIMIT_EXCEEDED",
            actor=str(user["_id"]) if user else "anonymous",
            target=request.url.path
        )
        raise
