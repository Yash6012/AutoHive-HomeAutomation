# RelayHub – Power-Driven Automation Core Delivering Seamless Device Control

RelayHub is a **multi-channel relay automation platform** built for the Raspberry Pi.  
It enables **manual relay switching**, **per-relay timed activation**, **visual status monitoring**, and **safe GPIO handling** — all through a clean and intuitive Tkinter-based GUI.

Whether you're powering appliances, controlling robotics, or orchestrating automation systems, RelayHub provides a reliable control backbone.

---

## ✨ Features

- **4-Relay Control Panel**
  - Individual ON/OFF control
  - Real-time state indicators (green = ON, red = OFF)
- **Per-Relay Timer Mode**
  - Enter delay in seconds
  - Relay auto-activates when timer completes
  - Live countdown timer displayed for each relay
- **Global Reset**
  - Cancels all timers
  - Turns OFF all relays
  - Displays confirmation popup
- **GPIO Safety**
  - Auto-detection of Raspberry Pi hardware  
  - Falls back to a mock GPIO library if running on non-Pi systems
  - Ensures GPIO cleanup on exit
- **Modular Design**
  - Easily remap GPIO pins
  - Add more relays by extending dictionaries

---
## 🧩 System Architecture
![img.png](img.png)

---
## 🧱 Hardware Requirements

- Raspberry Pi _(3/4 recommended)_
- 4-channel relay module _(5V recommended)_

### GPIO Pin Configuration (BCM)

RelayHub uses a flexible pin map, defined in `RELAY_PINS`:

| Relay | GPIO Pin |
|-------|----------|
| Relay 1 | GPIO 17 |
| Relay 2 | GPIO 27 |
| Relay 3 | GPIO 22 |
| Relay 4 | GPIO 23 |

These can be changed easily inside `main.py`.

---

## ⚠️ Safety Notice

If using relays to control **AC mains**, ensure:

- Proper isolation between Pi and mains voltage  
- Enclosure protection  
- Stable power supply  
- Compliance with electrical safety standards  

---

## 💻 Software Requirements

Install necessary dependencies:

```bash
sudo apt update
sudo apt install python3
pip install RPi.GPIO
```
#### ⚙️ How RelayHub Works
1. Hardware Detection & GPIO Setup
   - Each relay is mapped to a specific `Raspberry Pi BCM GPIO pin` through the `RELAY_PINS` dictionary, making relay control fully configurable.
2. Relay Control Logic
   - The function `control_relay` receives `ON/OFF` commands from the GUI
   - Writes the corresponding `HIGH/LOW` signal to the mapped `GPIO` pins
   - Physically switching the relay module.
   
   **(HIGH → Relay ON, LOW → Relay OFF)**
![Relay.png](Relay.png)
---

## ▶️ Running RelayHub
1. Connect your relay module to the Raspberry Pi using the GPIO pins.
2. Place all project files in the same directory.
3. Start RelayHub:
```bash
python3 main.py
```
You’ll see a window titled: **“Relay Supply System”**
**Behavior Overview**
- Press `ON` → relay activates
- Press `OFF` → relay deactivates 
- Enter seconds → click Set Timer → countdown begins 
- When timer completes → relay turns `ON` 
- Click Reset All Relays to cancel all timers 
- Close window → relays turn `OFF` and GPIO cleans up

## 🎯 System Components & Interface

![Circuit.png](Circuit.png)

![Relay_Supply_Hub.png](Relay_Supply_Hub.png)

---
