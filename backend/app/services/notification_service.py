from app.db.mongo import get_collection
from app.services.notification_channels.email import send_email
from app.services.notification_channels.webhook import send_webhook

rules_col = get_collection("notification_rules")
channels_col = get_collection("notification_channels")

def notify(event: str, payload: dict):
    rules = rules_col.find({"event": event, "enabled": True})

    for rule in rules:
        for channel_id in rule["channels"]:
            channel = channels_col.find_one({"_id": channel_id})

            if channel["type"] == "email":
                send_email(
                    channel["to"],
                    rule["subject"],
                    rule["template"].format(**payload),
                    channel["config"]
                )

            elif channel["type"] == "webhook":
                send_webhook(channel["url"], payload)
