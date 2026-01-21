import smtplib
from email.message import EmailMessage

def send_email(to, subject, body, config):
    msg = EmailMessage()
    msg["From"] = config["from"]
    msg["To"] = to
    msg["Subject"] = subject
    msg.set_content(body)

    with smtplib.SMTP(config["host"], config["port"]) as server:
        if config.get("tls"):
            server.starttls()
        server.login(config["username"], config["password"])
        server.send_message(msg)
