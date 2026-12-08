# **AuraLock – Face-Driven Access Control for Next-Generation Safety**

AuraLock is an intelligent facial-recognition–based security system designed for seamless, secure, and automated access control. It enables real-time face authentication, door unlocking for authorized users, intrusion alerts, and automated security responses—powered by Raspberry Pi and computer vision.

---

## 🚀 **Key Features**

- **Real-time face recognition** using `face_recognition`
- **Access control automation** via LEDs, buzzer, and GPIO
- **Intruder alert system** with:
  - Email notifications + attached intruder image  
  - Audible buzzer alarm  
  - Red LED warning  
- **Authorized user detection**
  - Green LED access-granted indicator  
  - Alarm suppression timer  
- **Ultrasonic sensor** for motion/distance-based security
- **Dataset builder + model trainer** for adding new users
- **Threaded processing** for smooth real-time performance

---
## System Architecture
![img.png](img.png)
---
## 📦 **Project Structure**
```bash
AuraLock/
│── facial_recognition.py # Main system controller
│── image_capture.py # Captures photos for dataset
│── model_training.py # Generates encodings.pickle
│── encodings.pickle # Face encoding database
│── dataset/
│   └── <PersonName>/
│       └── image files
```

---

## 🛠️ **Hardware Requirements**

- Raspberry Pi 3B+/4  
- Raspberry Pi Camera (Picamera2 supported)  
- HC-SR04 Ultrasonic Sensor  
- Buzzer  
- Green LED + Red LED  
- Jumper wires & resistors  
- Internet connection (for email alerts)

---

## 🧩 **Software Requirements**

Install required libraries:

```bash
sudo apt update
sudo apt install python3-opencv python3-pip libatlas-base-dev
pip3 install face_recognition numpy imutils picamera2 lgpio
```
Enable Camera interface
````bash 
sudo raspi-config
# Interface Options → Enable Camera
````
## 📥 1. Capture Face Images

Use this script to capture photos for a new authorized user:

```bash
python3 image_capture.py
# SPACE -> Capture photo
# Q -> Quit 
```
## 🧠 2. Train the Facial Recognition Model

Once images are collected, generate the encodings:
```bash
python3 model_training.py
```
This outputs:
```bash
encodings.pickle
```
## 🔐 3. Run AuraLock Smart Access System

Start the main real-time facial recognition and security system:
```bash
python3 facial_recognition.py
```

The system will:

- Detect and identify faces
- Unlock (via green LED) for authorized users
- Trigger alarms & send emails for intruders
- Display a live video preview
- Exit by pressing: q

---

## ✉️ Email Alert Setup

Edit these lines in facial_recognition.py:

* EMAIL_ADDRESS = "yourgmail@gmail.com"
* EMAIL_PASSWORD = "your-app-password"
* TO_EMAIL = "receiver@gmail.com"


#### ⚠️ Important
Use a Google App Password (not your actual Gmail password).
- Generate one here:
https://myaccount.google.com/apppasswords

## 🧭 System Behavior
### ✅ Authorized User Detected
- Green LED = ON
- Red LED = OFF 
- Buzzer = OFF 
- Alarm disabled for 10 seconds
- No email sent
### ❌ Unknown Person Detected

- Red LED = ON 
- Buzzer = Activated if distance > 5 cm 
- Intruder image is captured 
- Email alert sent every 30 seconds 
- Camera view shows label: Unknown

## 🎯 System Components & Interface
![Photo.jpg](Photo.jpg)
---
