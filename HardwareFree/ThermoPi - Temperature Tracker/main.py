# sensor_controller.py

import tkinter as tk
import threading
import time
from queue import Queue
from gui_tkinter import SensorGUI

# --- CORRECTED IMPORT LOGIC ---
try:
    import Adafruit_DHT
    import tm1637

    # When using the real library, the class is inside the module
    Display_Class = tm1637.TM1637
    print("✅ Running on Raspberry Pi with real sensor libraries.")
except ImportError:
    print("⚠️ Not on a Pi. Using mock sensor libraries for testing.")
    import mock_sensors as Adafruit_DHT
    # When using the mock, the class is imported directly
    from mock_sensors import TM1637 as Display_Class


class SensorController:
    """Handles sensor reading, display updates, and GUI interaction."""

    def __init__(self, root):
        self.root = root
        self.gui = None
        self.running = True
        self.data_queue = Queue()

        # Hardware Setup
        self.sensor_type = Adafruit_DHT.DHT11
        self.sensor_pin = 4

        # --- CORRECTED INSTANTIATION ---
        # This now correctly calls the class directly
        self.display = Display_Class(CLK=21, DIO=20, brightness=1.0)

        self.display.Show([8, 8, 8, 8])  # Indicate startup
        time.sleep(0.5)

        # Start the sensor reading in a separate thread
        self.thread = threading.Thread(target=self._sensor_reading_loop, daemon=True)
        self.thread.start()

        # Start the GUI update loop
        self.update_gui()

    def set_gui(self, gui):
        """Link the controller to the GUI instance."""
        self.gui = gui

    def _sensor_reading_loop(self):
        """Continuously reads sensor data and puts it in a queue."""
        while self.running:
            humidity, temperature = Adafruit_DHT.read_retry(self.sensor_type, self.sensor_pin)
            self.data_queue.put((temperature, humidity))
            time.sleep(2)  # Wait 2 seconds between readings

    def update_gui(self):
        """Checks the queue for new data and updates the GUI and 7-segment display."""
        try:
            temp, humidity = self.data_queue.get_nowait()

            if self.gui:
                self.gui.update_readings(temp, humidity)

            # Update the 7-segment display
            if temp is not None:
                temp_int = int(temp)
                hum_int = int(humidity)
                digits = [int(d) for d in f"{temp_int:02d}{hum_int:02d}"]
                self.display.Show(digits)
                self.display.ShowDoublepoint(True)
            else:
                self.display.Show([0x40, 0x40, 0x40, 0x40])  # Show dashes
                self.display.ShowDoublepoint(False)

        except Exception:
            # Queue is empty, just continue
            pass

        # Schedule the next check
        self.root.after(100, self.update_gui)

    def stop(self):
        """Safely stops the application."""
        print("\nExiting...")
        self.running = False
        self.thread.join(timeout=1)
        self.display.cleanup()
        self.root.destroy()


# --- Main Application Execution ---
if __name__ == "__main__":
    root = tk.Tk()
    controller = SensorController(root)
    gui = SensorGUI(root, "DHT11 Sensor Monitor", exit_callback=controller.stop)
    controller.set_gui(gui)

    root.protocol("WM_DELETE_WINDOW", controller.stop)
    root.mainloop()

