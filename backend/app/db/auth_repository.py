from app.db.mongo import get_collection

users = get_collection("users")
roles = get_collection("roles")
permissions = get_collection("permissions")
role_permissions = get_collection("role_permissions")
user_permissions = get_collection("user_permissions")

def get_user_by_email(email: str):
    return users.find_one({"email": email, "is_active": True})

def get_permissions_by_roles(role_list: list):
    rp = role_permissions.find({"role": {"$in": role_list}})
    perm_ids = [r["permission"] for r in rp]
    return list(permissions.find({"id": {"$in": perm_ids}}))

def get_user_direct_permissions(user_id: str):
    up = user_permissions.find({"user_id": user_id})
    perm_ids = [p["permission"] for p in up]
    return list(permissions.find({"id": {"$in": perm_ids}}))
