from datetime import datetime
from app.db.repositories import save_action

def audit(event: str, actor: str, target: str, meta=None):
    save_action({
        "event": event,
        "actor": actor,
        "target": target,
        "meta": meta or {},
        "timestamp": datetime.utcnow()
    })
