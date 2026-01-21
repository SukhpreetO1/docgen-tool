from app.db.mongo import get_collection

rate_limits_col = get_collection("rate_limits")

def get_rate_limit(scope: str, identifier: str) -> str | None:
    rule = rate_limits_col.find_one({
        "scope": scope,
        "identifier": identifier,
        "enabled": True
    })
    return rule["limit"] if rule else None
