# LumoWave – Harnesses AC Phase Control to Shape the Perfect Glow Every Time

LumoWave is a **Raspberry Pi–based AC dimmer system** that uses **phase-angle control** to adjust the brightness of an AC load (like a lamp or bulb).  
A clean **Tkinter GUI** lets you set brightness with a slider and apply a **temporary brightness level via a timer**, which then automatically reverts.

---

## ✨ Features

- **Live brightness control** (0–100%) using a slider
- **AC phase-angle dimming** via zero-cross detection and timed TRIAC triggering
- **Timer mode**:
  - Set brightness and duration (seconds)
  - Dimmer holds that brightness for that period
  - Automatically reverts to previous level after timeout
  - On-screen countdown
- **Reset** button:
  - Instantly turns brightness to 0% (OFF)
  - Cancels any active timers
- **Exit** button:
  - Stops timers
  - Cleans up GPIO
  - Closes the application
---

## 🧩 System Architecture 
![img.png](img.png)

---

## 🧱 Hardware Requirements

- **Raspberry Pi** _(Pi 3 / Pi 4)_
- AC load (_e.g., incandescent bulb or dimmable lamp_)
- **TRIAC dimmer circuit** including:
  - TRIAC
  
  ![Triac.jpg](Triac.jpg)
  - Zero-cross detection circuit feeding Pi ZERO_CROSS_PIN
    
  ![Graph.jpg](Graph.jpg)
  - Proper isolation and protection components
- Mains-rated components (heatsink, fuses, etc.)

#### GPIO Pins Used (BCM numbering) 
- `AC_LOAD_PIN = 8` – Output to TRIAC driver _(gate trigger signal)_
- `ZERO_CROSS_PIN = 7` – Input from zero-cross detector _(rising edge interrupt)_

#### ⚠️ High-Voltage Safety Warning
- This project uses **high-voltage mains AC**, which is **dangerous**☠️. 
- Attempt it only if you understand **mains wiring** and **electrical safety**. 
- Ensure proper `isolation`, `enclosures`, and `fuses are used at all times`. 
- Never work on `live circuits` under any circumstances. 
- If unsure, consult a qualified electrician.
---

## 💻 Software Requirements

**On your Raspberry Pi:**
```bash
sudo apt update
sudo apt install python3 python3-tk
pip install RPi.GPIO
```
### ⚙️ How LumoWave Works
**The DimmerController class:**

- Sets GPIO mode to BCM and configures:
- `ac_load_pin` as output
- `zero_cross_pin` as input with pull-up

**Phase Control Logic**

On every zero-cross (AC waveform passes through zero):
1. `zero_cross_detect` is called.
2. It calculates delay based on dimming level:
```bash
dim_time_us = int(75 * (100 - self.dimming_level))
delay_s = dim_time_us / 1_000_000.0
time.sleep(delay_s)
```
_Lower brightness → larger delay → less AC conduction angle._

3. After the delay, it outputs a short pulse to trigger the TRIAC:
```bash
GPIO.output(self.ac_load_pin, GPIO.HIGH)
time.sleep(10 / 1_000_000.0)  # ~10µs
GPIO.output(self.ac_load_pin, GPIO.LOW)
```
---
## ▶️ Running the Project

1. Wire your AC dimmer hardware carefully (with isolation and safety).
2. Copy project files to your Raspberry Pi.
3. From the project directory, run:
```bash
python3 main.py
```
You should see a window titled **“AC Dimmer Control”**.

- Move the slider → brightness changes in real time _(via phase control)_.
- Enter a `timer duration` in seconds and click **“Set with Timer”**:
  - Dimmer switches to the current slider brightness. 
  - Countdown label shows remaining seconds. 
  - After time runs out, brightness reverts to prior value.
- Click **Reset** _(Off)_:
  - Dimming level becomes `0%` _(off)_. 
  - Timer is cleared.
- Click **Exit** or close the window:
  - GPIO is cleaned up. 
  - Application closes cleanly.

## 🎯 System Components & Interface

![circuit.png](circuit.png)

![Window.png](Window.png)
---
