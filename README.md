# AutoHive

AutoHive is a collection of independent Python IoT prototypes for home automation, built mainly for Raspberry Pi GPIO with Tkinter interfaces. Each folder is a separate project covering one area: sensing, lighting, relays, security or weather. Run one project at a time and follow its local `README.md` for component details and wiring.

> - **Live demo (simulated):** _add link here_. 
> - **Hardware demo video:** _add link here_.

## Architecture

![img.png](img.png)

## Projects

| Project | Prototype | Entry point |
| --- | --- | --- |
| [`AquaSense`](AquaSense/) | Ultrasonic water-level indicator with LEDs and a seven-segment display | `Main.py` |
| [`AuraLock`](AuraLock/) | Face-recognition access prototype with LEDs, buzzer and optional email alerts | `facial_recognition.py` |
| [`ClimaTrack`](ClimaTrack/) | Tkinter weather, forecast, air-quality and map dashboard | `weather.py` |
| [`LightSense`](LightSense/) | LDR-based light and relay controller | `main.py` |
| [`LumoPulse`](LumoPulse/) | PWM LED brightness controller | `main.py` |
| [`LumoWave`](LumoWave/) | AC phase-dimming demonstration (educational) | `main.py` |
| [`MoveGuard`](MoveGuard/) | PIR motion detector with relay output and GUI | `main.py` |
| [`ProxiAlert`](ProxiAlert/) | Ultrasonic proximity alarm with GUI and optional email alerts | `main.py` |
| [`RelayHub`](RelayHub/) | GUI prototype for timed, multi-relay control | `main.py` |
| [`ThermoPi`](ThermoPi/) | DHT11 temperature/humidity monitor with optional TM1637 display | `main.py` |

## Quick Start

```bash
cd ProxiAlert
python3 main.py
```

Other entry points: `AquaSense/Main.py`, `AuraLock/facial_recognition.py`, `ClimaTrack/weather.py`.

**Requirements**
- Install the desktop and ClimaTrack Python dependencies from the repository root with `python -m pip install -r requirements.txt`. This file intentionally excludes face-recognition and Raspberry Pi hardware packages so a general desktop install does not try to build or install them.
- For AuraLock, install `python -m pip install -r AuraLock/requirements.txt` only on a compatible platform. `face-recognition` depends on `dlib`, which may require CMake and a C++ compiler and is not supported on every Python/OS combination.
- Install `Picamera2`, GPIO libraries (`lgpio`, `RPi.GPIO`, `gpiozero`) and sensor/display libraries for the target Raspberry Pi OS as needed; `Picamera2` depends on the system camera stack and is not included in the pip manifests.
- Tkinter projects need a graphical desktop session; Linux users may need to install `python3-tk` separately.
- ClimaTrack's speech feature also needs `mpg123` on Linux.
- `ClimaTrack` needs internet access and an OpenWeather API key. `AuraLock` needs its camera and a trained face-encoding file; generated datasets and `encodings.pickle` files are ignored by Git.

> *Note: -* Hardware applications will not run as-is on a standard desktop without compatible hardware and GPIO libraries.

## Mock Code for Hardware-Free-Simulation

`HardwareFree/` has desktop mock/emulator demos for some modules like `ProxiAlert`, `LumoPulse` while `ClimaTrack` uses live weather services. 

> *Note: -* These tests exercise software paths only; they do not verify wiring, timing accuracy or electrical behavior.


| Module | Mock entry file | Simulation method | What it simulates |
| --- | --- | --- | --- |
| LightSense | `LDR System - LightSense/main.py` | emulator | LDR input and relay output |
| LumoPulse | `PWM Control - LumoPulse/main.py` | mock_gpio | PWM LED duty cycle and timer controls |
| LumoWave | `AC Dimmer - LumoWave/main.py` | mock_gpio | GUI dimming level and timers |
| MoveGuard | `Motion Sensor - MoveGuard/main.py` | emulator | PIR input and relay status |
| ProxiAlert | `Door Alarm - ProxiAlert/main.py` | emulator | Ultrasonic echo input and buzzer output |
| RelayHub | `Relay Supply System - RelayHub/main.py` | emulator | Four relay controls and GUI state |
| ThermoPi | `Temperature - ThermoPi/main.py` | simulated input | Random temperature/humidity and display logging |

### Run a module

From the repository root, run the mock PWM GUI with:

```bash
cd "HardwareFree/PWM Control - LumoPulse"
python main.py
```

## Configuration and Credentials

Copy each example config to `config.json` in the project folder. Real `config.json` files are ignored by Git, so never commit them.


| Project | Settings | Environment variable alternative |
| --- | --- | --- |
| ClimaTrack | `openweathermap_api_key` | `OPENWEATHER_API_KEY` (takes precedence) |
| ProxiAlert | `email.sender`, `email.password`, `email.recipient` | `PROXIALERT_SMTP_SENDER`, `PROXIALERT_SMTP_PASSWORD`, `PROXIALERT_SMTP_RECIPIENT` |
| AuraLock | `authorized_users`, optional `email` values | `AURALOCK_SMTP_SENDER`, `AURALOCK_SMTP_PASSWORD`, `AURALOCK_SMTP_RECIPIENT` |


## Electrical and Sensor Safety

- **HC-SR04 Echo is a 5 V signal.** Raspberry Pi GPIO inputs are 3.3 V only. Use a voltage divider or logic-level shifter between Echo and the Pi before powering or testing.
- **Do not connect any module to mains voltage** without proper isolation, protection and review by a qualified person. This applies especially to `LumoWave` and any relay project switching an AC load.
- `LumoWave` is an educational prototype. Software-timed GPIO phase control is not a production safety controller.
- GPIO pin assignments are project-specific. Do not run multiple projects at once if they share pins or hardware.


## Known Limitations

- **Mains voltage:** no module has been reviewed for mains use. `LumoWave` and any relay project switching an AC load need proper isolation, protection and review by a qualified person.
- **LumoWave timing:** phase control is timed with `time.sleep()` in Python, so scheduler jitter makes the TRIAC firing point unreliable. Treat it as an educational prototype, not a safe mains dimmer.
- **LumoWave calibration:** the delay is `75 us x (100 - level)`, which caps at 7500 us regardless of mains frequency. On 50 Hz mains (10000 us half-cycle) the TRIAC still fires at about 135 degrees at level 0, leaving roughly 9 % residual output. The constant is calibrated for 60 Hz. Planned fix: scale the delay to the measured half-cycle and stop triggering at level 0.
- The hardware-free simulation verifies software logic only. It does not validate wiring, voltage levels, real relay switching, camera behavior, precise timing or mains safety.
- Simulated results depend on the mock implementations, so a passing simulation does not guarantee identical behavior on a Raspberry Pi.
- `AquaSense` tank calibration and percentage should be checked against actual tank geometry and sensor placement.

## License

This project is licensed under the [MIT License](LICENSE). It is provided as is, without warranty. See the Electrical and Sensor Safety section before connecting any module to real hardware.

## Author

**Yash Singh**

[LinkedIn](https://www.linkedin.com/in/yashsingh73/) · [GitHub](https://github.com/Yash6012) · yash7singh3@gmail.com