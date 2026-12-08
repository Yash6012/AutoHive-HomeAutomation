#  ️MoveGuard – Smart PIR-driven light control with on-screen relay activity.

️MoveGuard is a Raspberry Pi–based motion-activated system that detects movement using a PIR sensor and triggers a relay-controlled device (e.g., a light or siren). A desktop GUI built with Tkinter provides real-time feedback on motion status and relay state, along with visual indicators.

---

## ✨ Features

- **Real-time motion detection** using a PIR sensor.
- **Automatic relay control** (e.g., light ON/OFF) based on motion.
- **Auto-timeout**: turns the relay OFF after 10 seconds of inactivity.
- **Desktop GUI** (Tkinter) showing:
  - Motion status (Detected / No Motion)
  - Relay state (ON / OFF)
  - Animated motion GIF
  - Bulb image indicating light ON/OFF
- **Safe exit** button to clean up GPIO and close the app gracefully.

---

## 🧩 System Architecture
![img.png](img.png)

---
## 📂 Project Structure
```text
│── main.py 
│── gui_tkinter.py 
│── light_on.png 
│── light_off.png  
│── Working.md
```


All image files must be in the same directory as the Python scripts.

---

## 🧱 Hardware Requirements

- Raspberry Pi _(3 / 4 recommended)_
- PIR Motion Sensor _(e.g., HC-SR501)_
- Relay module _(5V)_
- Lamp or load connected to relay

### GPIO Pins (BCM)

| Pin | Purpose | Description |
|-----|---------|-------------|
| **GPIO 17** | `PIR_PIN` | Reads motion HIGH/LOW |
| **GPIO 27** | `RELAY_PIN` | Drives relay ON/OFF |

---

## 💻 Software Requirements

Install Python & GUI dependencies:

```bash
sudo apt update
sudo apt install python3 python3-tk
pip install pillow
pip install RPi.GPIO
```
#### ⚙️ How MoveGuard Works

##### The system:

1. Initializes **GPIO pins**
2. Launches a dedicated monitor thread
3. Checks PIR sensor every 0.5 seconds
4. When `motion is detected`:
   - Relay turns **ON** 
   - GUI updates to show **“Motion Detected”**
5. When `motion stops`:
   - A _10-second inactivity_ timer begins 
   - After timeout → relay turns **OFF** 
   - GUI updates to **“No Motion”**

```code
motion = GPIO.input(PIR_PIN)
if motion:
    GPIO.output(RELAY_PIN, True)
    last_motion_time = time.time()
else:
    if relay_on and time.time() - last_motion_time > 10:
        GPIO.output(RELAY_PIN, False)
```
---
## ▶️ Running the System

1. Wire PIR sensor & relay to Raspberry Pi
2. Place project files & images together
3. Run:
```bash
python3 main.py
```
You’ll **see:**
- A window titled **“Motion Sensor Automation”**
- Live motion status
- Relay ON/OFF indicator 
- Light bulb image changing
- Exit button for clean shutdown
**Behavior:**
- Move in front of sensor → `light ON` 
- Stay still for 10 seconds → `light OFF` 
- Status updates appear instantly in GUI

## 🎯 System Components & Interface
![photo_2_2025-06-23_06-01-10.jpg](photo_2_2025-06-23_06-01-10.jpg)

![Motion_Sensor_On.png](Motion_Sensor_On.png)

---
