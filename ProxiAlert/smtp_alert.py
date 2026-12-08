import smtplib
from email.mime.text import MIMEText
from datetime import datetime
import json
import os
from pathlib import Path


def _email_settings():
    config_path = Path(__file__).with_name("config.json")
    try:
        with config_path.open(encoding="utf-8") as config_file:
            config = json.load(config_file)
    except FileNotFoundError:
        config = {}

    email = config.get("email", {})
    return (
        os.environ.get("PROXIALERT_SMTP_SENDER") or email.get("sender", ""),
        os.environ.get("PROXIALERT_SMTP_PASSWORD") or email.get("password", ""),
        os.environ.get("PROXIALERT_SMTP_RECIPIENT") or email.get("recipient", ""),
    )

def send_alert():
    sender, password, receiver = _email_settings()
    if not sender or not password or not receiver:
        print("Email alert not sent; configure ProxiAlert email settings.")
        return False

    subject = "Security Alert: Door Breach Detected"
    body = f"Breach detected at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"

    msg = MIMEText(body)
    msg['Subject'] = subject
    msg['From'] = sender
    msg['To'] = receiver

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=5) as server:
            server.login(sender, password)
            server.sendmail(sender, receiver, msg.as_string())
            print("Alert email sent successfully!")
            return True
    except Exception as e:
        print("Error sending email:", e)
        return False
