# sensor_controller.py

import tkinter as tk
import threading
from queue import Empty, Queue
from gui_tkinter import SensorGUI

# --- CORRECTED IMPORT LOGIC ---
try:
    import Adafruit_DHT
    import tm1637

    # When using the real library, the class is inside the module
    Display_Class = tm1637.TM1637
    print("✅ Running on Raspberry Pi with real sensor libraries.")
except ImportError:
    print("⚠️ Libraries not installed .")
    print("Install Adafruit and TM1637 libraries.")


class SensorController:
    """Handles sensor reading, display updates, and GUI interaction."""

    def __init__(self, root):
        self.root = root
        self.gui = None
        self.stop_event = threading.Event()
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
        self.thread = threading.Thread(target=self._sensor_reading_loop)
        self.thread.start()

        # Start the GUI update loop
        self.update_gui()

    def set_gui(self, gui):
        """Link the controller to the GUI instance."""
        self.gui = gui

    def _sensor_reading_loop(self):
        """Continuously reads sensor data and puts it in a queue."""
        while not self.stop_event.is_set():
            humidity, temperature = Adafruit_DHT.read_retry(self.sensor_type, self.sensor_pin)
            self.data_queue.put((temperature, humidity))
            self.stop_event.wait(2)

    def update_gui(self):
        """Checks the queue for new data and updates the GUI and 7-segment display."""
        if self.stop_event.is_set():
            return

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

        except Empty:
            pass

        # Schedule the next check
        self.root.after(100, self.update_gui)

    def stop(self):
        """Safely stops the application."""
        if self.stop_event.is_set():
            return
        print("\nExiting...")
        self.stop_event.set()
        self._finish_stop()

    def _finish_stop(self):
        if self.thread.is_alive():
            self.root.after(50, self._finish_stop)
            return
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

