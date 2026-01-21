from app.db.mongo import get_collection

flags = get_collection("feature_flags")

def is_enabled(feature: str) -> bool:
    record = flags.find_one({"feature": feature})
    return record and record.get("enabled", False)
