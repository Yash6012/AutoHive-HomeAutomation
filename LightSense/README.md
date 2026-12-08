# LightSense – Ambient-aware Lighting Intelligence for Flawless Illumination

LightSense is a Raspberry Pi–based smart lighting controller that uses an **LDR (Light Dependent Resistor)** to sense ambient light levels and automatically **turn a light ON or OFF via a relay**.  

---

## ✨ Features

- Automatically turns **light ON in darkness** and **OFF when ambient light is detected**
- Uses **LDR sensor** to read environmental brightness
- Controls a **relay module** to switch an AC or DC light
- Simple **desktop GUI** using Tkinter:
  - Shows **“Light ON (Dark detected)”**
  - Shows **“Light OFF (Ambient detected)”**
- Updates status every **0.5 seconds** without blocking

---

## 🧩System Architecture
![img.png](img.png)
---
## 🛠 Hardware Requirements

- Raspberry Pi (any model with GPIO, e.g., Pi 3/4)
- LDR (Light Dependent Resistor)
- Fixed resistor for LDR voltage divider (e.g., 10kΩ)
- Relay module (5V or 3.3V logic compatible with Raspberry Pi)
- Light bulb / lamp (AC or DC, through relay)
- Breadboard and jumper wires

### Default GPIO Pins 

- LDR_PIN = 17 – Digital input from LDR circuit *(voltage divider + comparator or digital output)*
- RELAY_PIN = 27 – Output to relay module control pin

### ⚠️ Safety Note:

If you are switching mains AC with the relay, make sure:

- You understand high-voltage safety 
- You use proper insulation and terminals 
- You never touch exposed live wires
---

## 💻 Software Requirements

On Raspberry Pi (Raspberry Pi OS):

1. Enable GPIO and desktop (if using full GUI)
2. Install Python libraries (most are preinstalled):
```bash
sudo apt update
sudo apt install python3 python3-tk python3-rpi.gpio
```

## ⚙️ How It Works
- Reads LDR digital input:
  - GPIO.input(LDR_PIN) == 1 → Ambient light detected 
  - GPIO.input(LDR_PIN) == 0 → Dark detected 
- If ambient detected:
  - Sets relay LOW → light OFF 
  - GUI label: Light OFF (Ambient detected)
- If dark detected:
  - Sets relay HIGH → light ON 
  - GUI label: Light ON (Dark detected)
- GUI calls update_status() every 500 ms using:
```bash
root.after(500, update_status)
```
- On exit, GPIO is cleaned up using GPIO.cleanup().

## ▶️ Running LightSense

1. Boot your Raspberry Pi with the display connected (or via VNC).
2. Ensure wiring is correct and safe.
3. Open a terminal in the project folder.
```bash
python3 main.py
```


A window titled “LDR Light Control” will appear:
- If the room is bright → label shows:
  - *Light OFF (Ambient detected)*
- If the room is dark (cover LDR to test) → label shows:
  - *Light ON (Dark detected)*

## 🎯 System Components & Interface

![Circuit.png](Circuit.png)

![Light Control.png](Light%20Control.png)

![Light_Control_On.png](Light_Control_On.png)
---
