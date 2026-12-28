import os
import smtplib
from email.message import EmailMessage

ATTEMPTS = 3


def send(to, subject, text):
    host = os.environ.get("SMTP_HOST")
    if not host:
        return False
    msg = EmailMessage()
    msg["From"], msg["To"], msg["Subject"] = "rooms@example.com", to, subject
    msg.set_content(text)
    for _ in range(ATTEMPTS):
        try:
            with smtplib.SMTP(host, timeout=10) as smtp:
                smtp.send_message(msg)
            return True
        except OSError:
            continue
    return False
