from fastapi import Request, HTTPException

async def attach_tenant(request: Request):
    user = getattr(request.state, "user", None)

    if not user or "tenant_id" not in user:
        raise HTTPException(status_code=401, detail="Tenant not resolved")

    request.state.tenant_id = user["tenant_id"]
