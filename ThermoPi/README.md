# ThermoPi – Pi-Powered Temperature Analytics for Smarter Climate Control

ThermoPi is a **Raspberry Pi–based temperature and humidity monitoring system** designed for real-time climate insights.  
Using a **DHT11 sensor**, a responsive **Tkinter GUI**, and an optional **TM1637 7-segment display**, ThermoPi delivers continuous environmental analytics ideal for home automation, climate tuning, or IoT experimentation.

---

## ✨ Features

- **Live DHT11 temperature & humidity readings**
- **Smooth Tkinter GUI**
  - Large temperature & humidity display
  - Real-time clock
  - Status text (“Reading sensor…”, “Retrying…”, etc.)
- **TM1637 7-segment display support**
  - Shows temperature & humidity as 4 digits (e.g., 23°C & 55% → `2355`)
  - Automatic decimal toggle via colon
- **Multithreaded Sensor Reading**
  - Background thread handles sensor input
  - GUI remains smooth and responsive
- **Safe shutdown**
  - Stops background threads
  - Clears display
  - Closes GUI gracefully
---
## 🧩 System Architecture
![img.png](img.png)

---

## 🧱 Hardware Requirements

- **Raspberry Pi** _(3B / 4 / Zero WH)_
- **DHT11 temperature & humidity sensor**
- **TM1637 4-digit display** (optional)
- Jumper wires

### 📌 DHT11 Wiring (as shown in the diagram)

| DHT11 Pin | Connect To (Raspberry Pi) |
|-----------|---------------------------|
| **VCC**   | 3.3V (Pin 1 or Pin 17)    |
| **DATA**  | GPIO 4 (Pin 7)            |
| **GND**   | Ground (Pin 6 or Pin 9)   |

Wiring reference:
![RiPi interfacing with DHT11.png](RiPi%20interfacing%20with%20DHT11.png)

---

## 💻 Software Requirements

Install required dependencies:

```bash
sudo apt update
sudo apt install python3 python3-tk
pip install adafruit-circuitpython-dht
pip install tm1637
```

#### ⚙️ How ThermoPi Works
1. Background Sensor Reading Thread
2. A dedicated thread runs `_sensor_reading_loop()`, continuously reading:
   - Temperature `(°C)`
   - Humidity `(%)`
3. **Real-Time** GUI Updates
   - Retrieves fresh readings from the queue 
   - Updates temperature & humidity labels 
   - Displays a status message _(“Reading sensor…” or “Retrying…”)_
4. **TM1637** Display Output
   - When new data arrives, the 4-digit display updates the digits

## 🎯 System Components & Interface

![Circuit.jpg](Circuit.jpg)

![DHT11.png](DHT11.png)
---
