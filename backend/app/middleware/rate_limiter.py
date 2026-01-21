from slowapi import Limiter
from slowapi.util import get_remote_address
from redis import Redis
from fastapi import Request
from app.services.rate_limit_config import get_rate_limit

redis = Redis(host="redis", port=6379, decode_responses=True)

def key_func(request: Request):
    user = getattr(request.state, "user", None)
    if user:
        return f"user:{user['_id']}"
    return f"ip:{get_remote_address(request)}"

limiter = Limiter(
    key_func=key_func,
    storage_uri="redis://redis:6379"
)

def dynamic_limit(scope: str):
    def wrapper(request: Request):
        user = getattr(request.state, "user", None)
        identifier = "user" if user else "ip"

        limit = get_rate_limit(scope, identifier)
        return limit or "100/minute"  # safe fallback
    return wrapper
