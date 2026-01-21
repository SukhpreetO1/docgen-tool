from app.db.auth_repository import (
    get_permissions_by_roles,
    get_user_direct_permissions
)

def has_permission(user: dict, required_permission: str) -> bool:
    role_perms = get_permissions_by_roles(user.get("roles", []))
    user_perms = get_user_direct_permissions(str(user["_id"]))

    all_permissions = {p["id"] for p in role_perms + user_perms}

    return required_permission in all_permissions
