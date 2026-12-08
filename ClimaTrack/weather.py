import tkinter as tk
from tkinter import ttk
import requests
from datetime import datetime
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import folium
import webbrowser
import geocoder
import tempfile
import os
import json
from pathlib import Path
from gtts import gTTS


def load_api_key():
    config_path = Path(__file__).with_name("config.json")
    try:
        with config_path.open(encoding="utf-8") as config_file:
            config = json.load(config_file)
    except FileNotFoundError:
        config = {}
    if not isinstance(config, dict):
        raise ValueError("ClimaTrack configuration must be a JSON object")
    return os.environ.get("OPENWEATHER_API_KEY") or config.get("openweathermap_api_key", "")


API_KEY = load_api_key()

# 🔊 Speak using gTTS (Indian English) and mpg123
def speak(text):
    tts = gTTS(text, lang='en', tld='co.in')  # Indian accent
    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as fp:
        tts.save(fp.name)
        os.system(f"mpg123 {fp.name} > /dev/null 2>&1")
        os.remove(fp.name)

def get_location():
    return [28.61, 77.20]

def get_weather(lat, lon):
    url = "https://api.openweathermap.org/data/2.5/weather"
    return requests.get(
        url, params={"lat": lat, "lon": lon, "appid": API_KEY, "units": "metric"}, timeout=10
    ).json()

def get_forecast(lat, lon):
    url = "https://api.openweathermap.org/data/2.5/forecast"
    return requests.get(
        url, params={"lat": lat, "lon": lon, "appid": API_KEY, "units": "metric"}, timeout=10
    ).json()

def get_aqi(lat, lon):
    url = "https://api.openweathermap.org/data/2.5/air_pollution"
    res = requests.get(
        url, params={"lat": lat, "lon": lon, "appid": API_KEY}, timeout=10
    ).json()
    if "list" in res:
        aqi = res["list"][0]["main"]["aqi"]
        components = res["list"][0]["components"]
        return aqi, components
    return None, {}

def show_map(lat, lon):
    map_osm = folium.Map(location=[lat, lon], zoom_start=7)
    
    folium.TileLayer('cartodbpositron').add_to(map_osm)
    folium.TileLayer(
        tiles='https://tile.openweathermap.org/map/temp_new/{z}/{x}/{y}.png?appid=' + API_KEY,
        attr='OpenWeatherMap',
        name='Temperature',
        overlay=True
    ).add_to(map_osm)

    folium.TileLayer(
        tiles='https://tile.openweathermap.org/map/clouds_new/{z}/{x}/{y}.png?appid=' + API_KEY,
        attr='OpenWeatherMap',
        name='Clouds',
        overlay=True
    ).add_to(map_osm)

    folium.LayerControl().add_to(map_osm)

    map_file = tempfile.NamedTemporaryFile(delete=False, suffix=".html")
    map_osm.save(map_file.name)
    webbrowser.open('file://' + os.path.realpath(map_file.name))

def update_weather():
    if not API_KEY:
        city_label.config(text="Configure OPENWEATHER_API_KEY or ClimaTrack/config.json")
        return

    lat, lon = get_location()
    weather = get_weather(lat, lon)
    forecast = get_forecast(lat, lon)
    aqi, components = get_aqi(lat, lon)

    city_label.config(text=f"Weather in {weather['name']}")
    temp_label.config(text=f"Temperature: {weather['main']['temp']} °C")
    
    # 🔊 Speak the temperature using Indian voice
    speak(f"The current temperature in {weather['name']} is {weather['main']['temp']} degrees Celsius.")

    desc_label.config(text=f"Description: {weather['weather'][0]['description'].title()}")
    humidity_label.config(text=f"Humidity: {weather['main']['humidity']}%")
    wind_label.config(text=f"Wind Speed: {weather['wind']['speed']} m/s")

    if aqi:
        aqi_label.config(text=f"AQI Index: {aqi} (1=Good, 5=Very Poor)")
        aqi_details = '\n'.join([f"{k.upper()}: {v} µg/m³" for k, v in components.items()])
        aqi_comp_label.config(text=aqi_details)

    plot_forecast(forecast)
    show_map(lat, lon)

def plot_forecast(forecast):
    temps = []
    humidities = []
    times = []

    for entry in forecast["list"][:8]:  # next 24 hours (3-hour intervals)
        temps.append(entry["main"]["temp"])
        humidities.append(entry["main"]["humidity"])
        times.append(datetime.fromtimestamp(entry["dt"]).strftime('%H:%M'))

    fig, ax1 = plt.subplots(figsize=(5, 2.5))
    ax1.plot(times, temps, marker='o', label='Temp (°C)', color='orange')
    ax1.set_ylabel('Temperature (°C)', color='orange')
    ax1.tick_params(axis='y', labelcolor='orange')
    ax1.set_xticklabels(times, rotation=45)

    ax2 = ax1.twinx()
    ax2.plot(times, humidities, marker='x', label='Humidity (%)', color='blue')
    ax2.set_ylabel('Humidity (%)', color='blue')
    ax2.tick_params(axis='y', labelcolor='blue')

    plt.title("Next 24H Forecast")
    plt.tight_layout()

    for widget in graph_frame.winfo_children():
        widget.destroy()

    canvas = FigureCanvasTkAgg(fig, master=graph_frame)
    canvas.draw()
    canvas.get_tk_widget().pack()

# --- GUI Setup ---
root = tk.Tk()
root.title("Weather Dashboard")
root.geometry("600x700")

style = ttk.Style(root)
style.theme_use("clam")

city_label = ttk.Label(root, text="Detecting Location...", font=("Helvetica", 18))
city_label.pack(pady=10)

temp_label = ttk.Label(root, text="", font=("Helvetica", 14))
desc_label = ttk.Label(root, text="", font=("Helvetica", 14))
humidity_label = ttk.Label(root, text="", font=("Helvetica", 14))
wind_label = ttk.Label(root, text="", font=("Helvetica", 14))

temp_label.pack()
desc_label.pack()
humidity_label.pack()
wind_label.pack()

ttk.Separator(root, orient='horizontal').pack(fill='x', pady=10)

aqi_label = ttk.Label(root, text="AQI: Loading...", font=("Helvetica", 14, "bold"))
aqi_label.pack()

aqi_comp_label = ttk.Label(root, text="", font=("Courier", 10))
aqi_comp_label.pack()

ttk.Separator(root, orient='horizontal').pack(fill='x', pady=10)

graph_frame = ttk.Frame(root)
graph_frame.pack(pady=10)

update_weather()

root.mainloop()
