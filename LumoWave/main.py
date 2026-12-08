# ac_dimmer_control.py

import tkinter as tk
import time
from gui_tkinter import DimmerGUI

try:
    import RPi.GPIO as GPIO
    print("✅ Running on Raspberry Pi. RPi.GPIO imported successfully.")
except (ImportError, RuntimeError):
    print("❌ RPi.GPIO is not installed or not running on a Raspberry Pi.")
    print("👉 Please install it using:")
    print("    pip install RPi.GPIO")



class DimmerController:
    """Handles the hardware control for the AC dimmer."""

    def __init__(self, root, ac_load_pin, zero_cross_pin):
        self.root = root
        self.ac_load_pin = ac_load_pin
        self.zero_cross_pin = zero_cross_pin
        self.gui_app = None

        self.dimming_level = 100  # Start at full brightness (0-100)

        # Timer state
        self.timer_id = None
        self.countdown_id = None
        self.level_before_timer = 100

        self.setup_gpio()

    def set_gui_app(self, app):
        """Stores a reference to the GUI for updates."""
        self.gui_app = app

    def zero_cross_detect(self, channel):
        """Interrupt function triggered at each zero-crossing."""
        # Calculate delay based on dimming level. More dimming = more delay.
        # 75us is a common value per percentage point for 60Hz AC.
        dim_time_us = int(75 * (100 - self.dimming_level))

        # Python's time.sleep() is not precise enough for microseconds,
        # but it's the simplest approach without complex libraries.
        # For a real-world product, a more precise timing loop would be needed.
        delay_s = dim_time_us / 1_000_000.0
        time.sleep(delay_s)

        GPIO.output(self.ac_load_pin, GPIO.HIGH)
        time.sleep(10 / 1_000_000.0)  # 10us pulse to trigger the TRIAC
        GPIO.output(self.ac_load_pin, GPIO.LOW)

    def setup_gpio(self):
        """Sets up the GPIO pins and the interrupt."""
        GPIO.setmode(GPIO.BCM)
        GPIO.setup(self.ac_load_pin, GPIO.OUT)
        GPIO.setup(self.zero_cross_pin, GPIO.IN, pull_up_down=GPIO.PUD_UP)
        GPIO.add_event_detect(self.zero_cross_pin, GPIO.RISING, callback=self.zero_cross_detect)
        print("GPIO setup complete and interrupt attached.")

    def change_dimming_level(self, level):
        """Callback for the slider to update the dimming level."""
        self.dimming_level = level

    def set_level_with_timer(self, level, duration_s):
        """Sets brightness for a duration, then reverts."""
        self.cancel_all_timers()
        self.level_before_timer = self.gui_app.slider.get()
        self.change_dimming_level(level)

        duration_ms = duration_s * 1000
        self.timer_id = self.root.after(duration_ms, self.revert_level)
        self.update_countdown(duration_s)

    def update_countdown(self, seconds_left):
        if self.gui_app:
            self.gui_app.update_countdown_display(seconds_left)
        if seconds_left > 0:
            self.countdown_id = self.root.after(1000, lambda: self.update_countdown(seconds_left - 1))

    def revert_level(self):
        """Reverts brightness after the timer finishes."""
        revert_to = int(self.level_before_timer)
        self.change_dimming_level(revert_to)
        if self.gui_app:
            self.gui_app.slider.set(revert_to)
            self.gui_app.update_countdown_display(0)
        self.timer_id = None

    def cancel_all_timers(self):
        if self.timer_id:
            self.root.after_cancel(self.timer_id)
        if self.countdown_id:
            self.root.after_cancel(self.countdown_id)
        self.timer_id = self.countdown_id = None

    def reset(self):
        """Resets the dimmer to 0% (off) and cancels timers."""
        self.cancel_all_timers()
        self.change_dimming_level(0)
        if self.gui_app:
            self.gui_app.slider.set(0)
            self.gui_app.update_countdown_display(0)
        print("Dimmer reset to OFF.")

    def stop(self):
        """Safely stops the application and cleans up GPIO."""
        print("\nCleaning up GPIO...")
        self.cancel_all_timers()
        GPIO.cleanup()
        self.root.destroy()


# --- Main Application Execution ---
if __name__ == "__main__":
    AC_LOAD_PIN = 8  # BCM Pin 8 (Physical pin 24)
    ZERO_CROSS_PIN = 7  # BCM Pin 7 (Physical pin 26)

    root = tk.Tk()

    controller = DimmerController(root, AC_LOAD_PIN, ZERO_CROSS_PIN)

    # Create a dictionary of callbacks
    callbacks = {
        'slider': controller.change_dimming_level,
        'timer': controller.set_level_with_timer,
        'reset': controller.reset,
        'exit': controller.stop
    }

    app = DimmerGUI(root, "AC Dimmer Control", **callbacks)

    controller.set_gui_app(app)  # Give controller access to the GUI instance
    root.protocol("WM_DELETE_WINDOW", controller.stop)  # Ensure clean exit on window close
    root.mainloop()
