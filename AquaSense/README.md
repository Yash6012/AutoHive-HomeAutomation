# AquaSense – Pi-Controlled Water Level Automation for Reliable Flow Management

AquaSense is a **Raspberry Pi–powered smart water level monitoring and automation system** designed to provide real-time tank insights, display percentage levels and activate LED indicators.  
Using an **ultrasonic sensor** for distance detection, a **7-segment LED display**, and **RGB LED alerts**, AquaSense delivers continuous, accurate water level analytics—ideal for home tanks, reservoirs, and automated water systems.

---

## ✨ Features

- **Accurate ultrasonic water-level measurement** (HC-SR04 compatible)
- **Real-time percentage display** via 7-segment LED encoding
- **RGB LED alerting** based on tank level zones:
  - Red → High range (66–100%)
  - Green → Mid range (33–65%)
  - Blue → Low range (1–32%)
- **Blink-based level visualization** using encoded numeric display
- **Built-in diagnostics**
  - Component check routine
  - Display reset patterns
- **Safe shutdown** on keyboard interrupt with GPIO cleanup

---
## 🧩 System Architecture
![img.png](img.png)

---

## 🧱 Hardware Requirements

- **Raspberry Pi** (BCM GPIO supported)
- **Ultrasonic Sensor** (HC-SR04)
- **RGB LEDs**
- **7-Segment LED** driven via GPIOZero-controlled LEDs

### 📌 GPIO Pin Usage

| Purpose              | GPIO Pins                        |
|----------------------|----------------------------------|
| RGB LEDs             | 17 (R), 27 (G), 22 (B)           |
| 7-seg segments       | Multiple pins (0,5,10,9,11,13,6) |
| Level indicator LEDs | Pins 4 and 3                     |
| HC-SR04 Trigger      | GPIO 18                          |
| HC-SR04 Echo         | GPIO 24                          |

Water tank capacity is scaled to **140 cm** (modifiable).

---

## 💻 Software Requirements

Install required dependencies:

```bash
sudo apt update
sudo apt install python3 python3-pip
pip install gpiozero
```

### ⚙️ How AquaSense Works
1. Ultrasonic Water Level Measurement
   - The HC-SR04 sensor sends a trigger pulse and measures echo duration to calculate distance:
        ```text
        distance = (time_elapsed * 34300) / 2   # Distance
        p = (int(d) / 100) * 100                # Percentage Level Calculation 
        ```
        ![Ultrasonic.png](Ultrasonic.png)
1. LED Indicator Logic
   - Tank status LEDs blink based on water level category:
   
        | Level Range | LED Color | Color |
        |-------------|-----------|-------|
        | ≥ 66%       | Red       | 🔴    |
        | 33–65%      | Green     | 🟢    |
        | 1–32%       | Blue      | 🔵    |

2. 7-Segment Display Output
   - Segment **LEDs** _(A–G)_ are controlled through lists such as `s0, s1, … s9,` with `play()` activating a digit on the display.
   ![7 segment display.png](7%20segment%20display.png)

---
## ▶️ Running AquaSense
1. Connect all components as per GPIO mapping.
2. Run the script:
    ```bash
   python3 main.py
    ```
3. View:
   - Continuous distance readings 
   - Blinking `RGB` level indicators 
   - `7-seg` water percentage display
4. Press `CTRL + C` to exit safely.

## 🎯 System Components & Interface

![Circuit.jpg](Circuit.jpg)

![Working_circuit.jpg](Working_circuit.jpg)
---
