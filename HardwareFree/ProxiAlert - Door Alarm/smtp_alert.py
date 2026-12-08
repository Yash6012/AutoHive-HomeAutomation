import smtplib
from email.mime.text import MIMEText
from datetime import datetime

def send_alert():
    sender = "your_email@gmail.com"
    password = "your_app_password"   # Use app-specific password if Gmail
    receiver = "receiver_email@gmail.com"
    subject = "Security Alert: Door Breach Detected"
    body = f"Breach detected at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"

    msg = MIMEText(body)
    msg['Subject'] = subject
    msg['From'] = sender
    msg['To'] = receiver

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(sender, password)
            server.sendmail(sender, receiver, msg.as_string())
            print("Alert email sent successfully!")
    except Exception as e:
        print("Error sending email:", e)
