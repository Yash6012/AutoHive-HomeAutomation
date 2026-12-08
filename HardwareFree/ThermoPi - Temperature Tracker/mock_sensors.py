# mock_sensors.py
# A dummy library to simulate sensor hardware for development on non-Pi machines.

import random
import time

# --- Mock Adafruit_DHT ---
DHT11 = 11


def read_retry(sensor, pin):
    """Simulates reading from the DHT11 sensor."""
    # Occasionally simulate a failed reading
    if random.random() < 0.1:  # 10% chance of failure
        print("[MOCK SENSOR] Failed to get valid readings.")
        return None, None

    # Return random, plausible values
    temp = round(random.uniform(20.0, 30.0), 2)
    humidity = round(random.uniform(40.0, 60.0), 2)
    print(f"[MOCK SENSOR] Reading: Temp={temp}°C, Humidity={humidity}%")
    return humidity, temp


# --- Mock tm1637 ---
class TM1637:
    """Simulates the 4-digit 7-segment display."""

    def __init__(self, CLK, DIO, brightness):
        print(f"[MOCK DISPLAY] Initialized on CLK={CLK}, DIO={DIO} with brightness={brightness}")

    def Show(self, digits):
        print(f"[MOCK DISPLAY] Showing digits: {digits}")

    def ShowDoublepoint(self, show):
        print(f"[MOCK DISPLAY] Doublepoint set to: {show}")

    def cleanup(self):
        print("[MOCK DISPLAY] Cleanup complete.")
