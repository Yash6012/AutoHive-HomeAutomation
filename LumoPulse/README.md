# LumoPulse – Smart Pi-Based Lighting System Offering Granular Brightness Control

LumoPulse is a **Raspberry Pi–based PWM lighting controller** that lets you adjust LED brightness with fine-grained control and schedule temporary brightness levels via a built-in timer.

A **Tkinter GUI** provides a smooth desktop interface with:

- A brightness slider (0–100%)
- A timer that holds a chosen brightness for N seconds, then reverts
- Reset and Exit controls

---

## ✨ Features

- **Granular PWM dimming** (0–100% duty cycle)
- **Live brightness control** using a GUI slider
- **Timed brightness mode**:
  - Set a brightness and duration (seconds)
  - LED holds that brightness for the set time, then returns to the previous value
  - On-screen countdown
- **Reset** button to instantly turn LED off and cancel timers
- **Graceful shutdown**:
  - Stops PWM
  - Cleans up GPIO pins
- **Dev-friendly**:
  - Uses real `RPi.GPIO` on a Pi
  - Falls back to `mock_gpio` when not on a Pi, for desktop testing :contentReference[oaicite:2]{index=2}  

---

## 🧩 System Architecture
![img.png](img.png)

---
## 🧱 Hardware Requirements

- Raspberry Pi with GPIO (e.g., Pi 3 / 4)
- 1× LED 
- 1× Current-limiting resistor *(e.g., 220Ω–470Ω)*
- Breadboard and jumper wires 

### Default Pin Mapping
- **LED_PIN** = 12 *(BOARD numbering)*
  - Physical **Pin 12** = **GPIO18** *(supports hardware PWM)*
- Ground – any GND pin 
### Wiring Overview 
- Connect **LED anode → resistor → Pin 12** 
- Connect **LED cathode → GND**

### ⚠️ Note: 
- This example is for a single LED. For higher loads *(e.g., strips)*, use a proper **MOSFET / driver**.
- Residual output at 0% on 50 Hz mains due to a delay range calibrated for 60 Hz.

---
## 💻 Software Requirements

On the Raspberry Pi:
```bash
sudo apt update
sudo apt install python3 python3-tk python3-rpi.gpio
```

### ⚙️ How LumoPulse Works

- Sets up GPIO.BOARD mode and configures the LED pin as output 
- Creates a GPIO.PWM(pin, frequency) controller (default 1000 Hz)
- Exposes:
  - `change_duty_cycle(duty)` – updates brightness
  - `set_brightness_with_timer(duty, duration_s)` – applies brightness for N seconds, then reverts 
  - `reset()` – turns LED off and clears timers 
  - `stop()` – stops PWM and calls GPIO.cleanup()
---

## ▶️ Running the Project
**On Raspberry Pi (with real hardware)**

1. Wire the LED and resistor to Pin 12 and GND. 
2. Clone / copy the project to your Pi. 
3. From the project directory, run:
```bash
python3 main.py
```

You should see a window titled **“Raspberry Pi PWM Control”**.

- Move the **slider** → LED brightness changes in real time. 
- Enter a duration (s) and click **“Set with Timer”**:
  - _LED switches_ to the current slider brightness. 
  - Countdown appears. 
  - After N seconds, brightness automatically reverts.
- Click **Reset** to immediately:
  - Turn _LED fully off._
  - Cancel any timers.
- Close the window or click **Exit** to:
  - Stop _PWM_
  - Clean up GPIO pins
  - Exit the app

## 🎯 System Components & Interface

![Circuit.png](Circuit.png)
![Window.png](Window.png)
---
