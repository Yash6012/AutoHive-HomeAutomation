import face_recognition
import cv2
import numpy as np
from picamera2 import Picamera2
import time
import pickle
import lgpio
import threading
import uuid
import os
import json
import smtplib
from email.message import EmailMessage
from pathlib import Path

CONFIG_PATH = Path(os.environ.get(
    "AURALOCK_CONFIG",
    Path(__file__).resolve().parents[3] / "AuraLock" / "config.json",
))
try:
    with CONFIG_PATH.open(encoding="utf-8") as config_file:
        config = json.load(config_file)
except FileNotFoundError:
    config = {}

if not isinstance(config, dict):
    raise ValueError("AuraLock configuration must contain JSON objects")
email_config = config.get("email", {})
if not isinstance(email_config, dict):
    raise ValueError("AuraLock email configuration must be a JSON object")
configured_users = config.get("authorized_users", [])
if not isinstance(configured_users, list) or any(
    not isinstance(name, str) for name in configured_users
):
    raise ValueError("authorized_users must be a list of names")
AUTHORIZED_USERS = {
    name.strip().casefold()
    for name in configured_users
    if name.strip()
}
EMAIL_ADDRESS = os.environ.get("AURALOCK_SMTP_SENDER") or email_config.get("sender", "")
EMAIL_PASSWORD = os.environ.get("AURALOCK_SMTP_PASSWORD") or email_config.get("password", "")
TO_EMAIL = os.environ.get("AURALOCK_SMTP_RECIPIENT") or email_config.get("recipient", "")

def send_email_alert(subject, body, attachment_path=None):
    if not EMAIL_ADDRESS or not EMAIL_PASSWORD or not TO_EMAIL:
        print("Email alert not sent; configure AuraLock email settings.")
        return False
    msg = EmailMessage()
    msg.set_content(body)
    msg["Subject"] = subject
    msg["From"] = EMAIL_ADDRESS
    msg["To"] = TO_EMAIL

    if attachment_path and os.path.exists(attachment_path):
        with open(attachment_path, "rb") as f:
            file_data = f.read()
            file_name = os.path.basename(attachment_path)
            msg.add_attachment(file_data, maintype="image", subtype="jpeg", filename=file_name)

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=5) as server:
            server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            server.send_message(msg)
        print("✅ Email sent successfully!")
        return True
    except Exception as e:
        print(f"❌ Email sending failed: {e}")
        return False

# GPIO Setup
GREEN_LED = 17
RED_LED = 27
TRIG = 23
ECHO = 24
BUZZER = 18

chip = lgpio.gpiochip_open(0)
lgpio.gpio_claim_output(chip, GREEN_LED)
lgpio.gpio_claim_output(chip, RED_LED)
lgpio.gpio_claim_output(chip, TRIG)
lgpio.gpio_claim_input(chip, ECHO)
lgpio.gpio_claim_output(chip, BUZZER)

# Initial states
lgpio.gpio_write(chip, GREEN_LED, 0)
lgpio.gpio_write(chip, RED_LED, 1)
lgpio.gpio_write(chip, BUZZER, 0)

# Global flags
face_detected = False
ignore_alarm_until = 0
last_alert_time = 0

# Load face encodings
print("[INFO] Loading encodings...")
with open("encodings.pickle", "rb") as f:
    data = pickle.loads(f.read())
known_face_encodings = data["encodings"]
known_face_names = data["names"]

# Camera setup
picam2 = Picamera2()
picam2.configure(picam2.create_preview_configuration(main={"format": 'XRGB8888', "size": (1920, 1080)}))
picam2.start()

cv_scaler = 4

def face_recognition_loop():
    global face_detected, ignore_alarm_until, last_alert_time

    while True:
        frame = picam2.capture_array()
        resized = cv2.resize(frame, (0, 0), fx=(1 / cv_scaler), fy=(1 / cv_scaler))
        rgb = cv2.cvtColor(resized, cv2.COLOR_BGR2RGB)

        boxes = face_recognition.face_locations(rgb)
        encodings = face_recognition.face_encodings(rgb, boxes, model='large')
        names = []
        detected_authorized_user = False

        for encoding in encodings:
            matches = face_recognition.compare_faces(known_face_encodings, encoding)
            name = "Unknown"
            face_distances = face_recognition.face_distance(known_face_encodings, encoding)
            best_match_index = np.argmin(face_distances)

            if matches[best_match_index]:
                name = known_face_names[best_match_index]
                if name.casefold() in AUTHORIZED_USERS:
                    detected_authorized_user = True
                    ignore_alarm_until = time.monotonic() + 10
                    lgpio.gpio_write(chip, GREEN_LED, 1)
                    lgpio.gpio_write(chip, RED_LED, 0)
            else:
                name = "Unknown"

            names.append(name)

            if name.casefold() not in AUTHORIZED_USERS and time.monotonic() - last_alert_time > 30:
                filename = f"/home/pi/intruder_{uuid.uuid4().hex}.jpg"
                cv2.imwrite(filename, frame)
                send_email_alert(
                    subject="🚨 Unauthorized Face Detected",
                    body=f"A non-authorized person ('{name}') was detected.",
                    attachment_path=filename
                )
                last_alert_time = time.monotonic()

        if not detected_authorized_user:
            if time.monotonic() > ignore_alarm_until:
                lgpio.gpio_write(chip, GREEN_LED, 0)
                lgpio.gpio_write(chip, RED_LED, 1)
            face_detected = False
        else:
            face_detected = True

        # Display face boxes
        for (top, right, bottom, left), name in zip(boxes, names):
            top *= cv_scaler
            right *= cv_scaler
            bottom *= cv_scaler
            left *= cv_scaler
            cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
            cv2.putText(frame, name, (left, top - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

        cv2.imshow("Face Recognition", frame)
        if cv2.waitKey(1) == ord("q"):
            break

def get_distance():
    lgpio.gpio_write(chip, TRIG, 1)
    time.sleep(0.00001)
    lgpio.gpio_write(chip, TRIG, 0)

    start = time.time()
    while lgpio.gpio_read(chip, ECHO) == 0:
        start = time.time()
    while lgpio.gpio_read(chip, ECHO) == 1:
        stop = time.time()

    elapsed = stop - start
    return (elapsed * 34300) / 2

def door_alarm_loop():
    while True:
        if time.monotonic() < ignore_alarm_until:
            lgpio.gpio_write(chip, BUZZER, 0)
        elif not face_detected:
            distance = get_distance()
            print(f"[ALARM] Distance: {distance:.2f} cm")
            if distance > 5:
                lgpio.gpio_write(chip, BUZZER, 1)
            else:
                lgpio.gpio_write(chip, BUZZER, 0)
        else:
            lgpio.gpio_write(chip, BUZZER, 0)
        time.sleep(1)

try:
    print("[SYSTEM] Smart Door System Running...")
    t1 = threading.Thread(target=face_recognition_loop)
    t2 = threading.Thread(target=door_alarm_loop)
    t1.start()
    t2.start()
    t1.join()
    t2.join()

except KeyboardInterrupt:
    print("\n[EXIT] Cleaning up...")
    lgpio.gpio_write(chip, GREEN_LED, 0)
    lgpio.gpio_write(chip, RED_LED, 0)
    lgpio.gpio_write(chip, BUZZER, 0)
    lgpio.gpiochip_close(chip)
    picam2.stop()
    cv2.destroyAllWindows()
