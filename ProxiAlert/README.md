# ProxiAlert – Proximity-Based Entry Detection and Alert System

ProxiAlert is a **Raspberry Pi–powered entry alert solution** that uses an **ultrasonic distance sensor** to detect door movement or approaching individuals.  
A polished **Tkinter GUI** provides real-time distance monitoring and system arming controls, while a **buzzer** and **email alert system** notify you instantly of suspicious entry.

---

## ✨ Features

- **Ultrasonic distance-based door/entry detection**
- **Arming/Disarming system** from the GUI
- **Adaptive baseline measurement** for entry threshold
- **Instant alert system**:
  - Loud buzzer activation
  - Automatic security email with timestamp
- **Animated GUI**:
  - Armed/Disarmed GIF animation
  - Live distance readout in cm
  - Status indicator with color-coded button states
- **Clean Exit** button:
  - Stops monitoring thread
  - Cleans up GPIO
  - Closes application safely

---
## 🧩 System Architecture
![img.png](img.png)

---
## 📂 Project Structure
```text
│── main.py 
│── gui_tkinter.py 
│── smtp_alert.py
│── Working.md
```
---
## 🧱 Hardware Requirements

- **Raspberry Pi** _(3 or 4 recommended)_
- **Ultrasonic Sensor** _(HC-SR04 or equivalent)_
- **Buzzer Module**

### GPIO Pins (BCM)

| Pin | Purpose | Description |
|-----|---------|-------------|
| **GPIO 23** | TRIG | Ultrasonic trigger signal |
| **GPIO 24** | ECHO | Ultrasonic echo return |
| **GPIO 18** | BUZZER | Audible alert output |

---

## ⚠️ Safety Notice

- Ultrasonic sensors are low-voltage and safe, but always verify wiring.
- For email alerts, use **app-specific passwords** when required (e.g., Gmail).
- Do not expose credentials directly in public code.

---

## 💻 Software Requirements

Install required packages:

```bash
sudo apt update
sudo apt install python3 python3-tk
pip install pillow
pip install RPi.GPIO
```
##### ⚙️ How ProxiAlert Works
Every cycle:
1. A **baseline distance** is measured at startup _(normal closed-door or idle state)_
2. Sensor continuously reads distance:
```text
duration = pulse_end - pulse_start
distance = duration * 17150
```
3. GUI is updated with:
```text
gui.update_distance(dist)
```
4. If system is armed and the distance increases beyond +5 cm from baseline:
   - Buzzer activates 
   - Email alert is sent 
   - Alert triggers only once until system is reset

---
## ▶️ Running ProxiAlert
**Run:**
```bash
python3 main.py
```
You’ll see a window titled **“Door Security System”**.

**Expected Behavior**
- **Disarmed Mode**
  - Distance is displayed 
  - Unlocked GIF animates
- **Armed Mode**
  - Locked GIF animates 
  - Distance still updates
- **Breach** _(distance increases beyond threshold)_
  - Buzzer turns ON for 5 seconds 
  - Email alert is sent once
- **Exit**
  - GPIO is safely cleaned up 
  - GUI closes

## 🎯 System Components & Interface
![photo_5_2025-06-23_06-01-10.jpg](Circuit.jpg)

![Door_Alarm_System_Armed.png](Door_Alarm_System_Armed.png)

---
