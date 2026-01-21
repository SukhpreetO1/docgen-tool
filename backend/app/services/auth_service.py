from app.db.auth_repository import get_user_by_email
from app.services.password_service import verify_password
from app.services.token_service import create_access_token
from app.services.log_service import log

def authenticate_user(email: str, password: str):
    user = get_user_by_email(email)
    if not user:
        return None

    if not verify_password(password, user["password_hash"]):
        return None

    token = create_access_token({
        "user_id": str(user["_id"]),
        "roles": user.get("roles", [])
    })

    log("info", "User logged in", {"email": email})
    return token
