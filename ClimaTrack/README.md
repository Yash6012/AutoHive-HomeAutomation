# **ClimaTrack – Real-Time Climate Intelligence Ensuring Perfect Environmental Balance**

ClimaTrack is a powerful, GUI-based climate monitoring system that provides **live weather**, **air quality**, **24-hour forecasting**, an **interactive climate map**, and **voice feedback** — all in real time.  
It ensures complete environmental awareness using OpenWeather APIs, Tkinter UI, Folium maps, and gTTS voice output.

---

## 🌦️ Features

- 🌡️ **Live Weather Updates** (Temp, humidity, wind speed, conditions)  
- 📉 **24-Hour Weather Forecast Graph** (Temp + Humidity)  
- 🌫️ **Air Quality Index (AQI)** + pollutant breakdown  
- 🎤 **Voice Temperature Feedback** (Indian accent via gTTS)  
- 🗺️ **Interactive Climate Map** with:
  - Temperature overlay  
  - Clouds overlay  
  - Layer toggles  
- 📍 **Location auto-detection** (static lat/long defined in code)  
- 🖥️ **Modern Tkinter-based desktop GUI**  
- 🔄 **Instant updates** whenever the app is opened  

---
## System Architecture 
![img .png](img.png)

---
## 🛠️ Requirements

Install the required dependencies:

```bash
pip install requests matplotlib folium geocoder gTTS
sudo apt install mpg123
```
## 🔑 OpenWeather API Key Setup
Inside weather.py, replace this:
```bash
API_KEY = "your_api_key_here"
```
- Get your free API key from:
https://openweathermap.org/api
---
## ▶️ Run the Application
Simply execute:
```bash
python3 weather.py
```

### ClimaTrack will automatically:

- Detect latitude and longitude 
- Fetch current weather 
- Speak the current temperature aloud 
- Fetch 24-hour forecast 
- Fetch Air Quality Index (AQI)
- Generate a dynamic forecast graph 
- Open an interactive map in your browser
---
## 🧠 How It Works
### ✔️ Weather Data Fetching

Uses OpenWeather’s:
- */weather* for real-time data 
- */forecast* for 3-hour interval forecasts 
- */air_pollution* for AQI & pollutants

### ✔️ Voice Announcements

Uses gTTS (Google Text-to-Speech):
```bash
speak("The current temperature is XX degrees Celsius.")
# Audio plays using mpg123.
```

### ✔️ Interactive Climate Map

Created with Folium:

- Temperature layer 
- Cloud coverage layer 
- Zoom & pan map 
- Opens automatically in browser

### ✔️ Forecast Graph

Embedded into Tkinter using matplotlib:

- Temperature line (orange)
- Humidity line (blue)
- Time axis (3-hour steps)
---
## 📊 Data Displayed in GUI

ClimaTrack shows:

- Current city 
- Temperature (°C)
- Weather description 
- Humidity (%)
- Wind speed (m/s)
- AQI level (1–5)
- Detailed pollutant readings (NO₂, PM₂.₅, CO, SO₂, etc.)
- 24-hour trend graph

## 🎯 System Components & Interface
![Weather Dashboard.png](Weather%20Dashboard.png)
---
