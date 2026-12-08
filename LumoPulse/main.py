import tkinter as tk
from gui_tkinter import PWMControlGUI  # Make sure your GUI file is named pwm_gui.py

try:
    import RPi.GPIO as GPIO
    print("✅ Running on Raspberry Pi. RPi.GPIO imported successfully.")
except (ImportError, RuntimeError):
    print("❌ RPi.GPIO is not installed or not running on a Raspberry Pi.")
    from mock_gpio import GPIO
    print("👉 Please install it using:")
    print("    pip install RPi.GPIO")



class PWMLedController:
    """Handles the hardware control of the PWM LED, including timers."""

    def __init__(self, root, pin, frequency=1000):
        self.root = root
        self.pin = pin
        self.frequency = frequency
        self.gui_app = None

        self.main_timer_id = None
        self.countdown_timer_id = None
        self.duty_cycle_before_timer = 0

        GPIO.setwarnings(False)
        GPIO.setmode(GPIO.BOARD)
        GPIO.setup(self.pin, GPIO.OUT)

        self.pwm_controller = GPIO.PWM(self.pin, self.frequency)
        self.pwm_controller.start(0)

    def set_gui_app(self, app):
        self.gui_app = app

    def change_duty_cycle(self, duty_cycle):
        self.pwm_controller.ChangeDutyCycle(float(duty_cycle))

    def set_brightness_with_timer(self, duty_cycle, duration_s):
        self.cancel_timer()
        self.duty_cycle_before_timer = self.gui_app.slider.get()
        self.change_duty_cycle(duty_cycle)
        duration_ms = duration_s * 1000
        self.main_timer_id = self.root.after(duration_ms, self.revert_brightness)
        self.update_countdown(duration_s)

    def update_countdown(self, seconds_left):
        if self.gui_app:
            self.gui_app.update_countdown_display(seconds_left)
        if seconds_left > 0:
            self.countdown_timer_id = self.root.after(1000, lambda: self.update_countdown(seconds_left - 1))

    def revert_brightness(self):
        revert_to = float(self.duty_cycle_before_timer)
        self.change_duty_cycle(revert_to)
        if self.gui_app:
            self.gui_app.slider.set(revert_to)
            self.gui_app.update_countdown_display(0)
        self.main_timer_id = None

    def cancel_timer(self):
        if self.main_timer_id:
            self.root.after_cancel(self.main_timer_id)
            self.main_timer_id = None
        if self.countdown_timer_id:
            self.root.after_cancel(self.countdown_timer_id)
            self.countdown_timer_id = None

    def reset(self):
        """Resets the LED and timers."""
        print("Resetting...")
        self.cancel_timer()
        self.change_duty_cycle(0)
        if self.gui_app:
            self.gui_app.slider.set(0)
            self.gui_app.update_countdown_display(0)

    def stop(self):
        """Stops PWM and cleans up GPIO pins."""
        self.cancel_timer()
        self.pwm_controller.stop()
        GPIO.cleanup()


# --- Main Application ---
if __name__ == "__main__":
    LED_PIN = 12
    root = tk.Tk()

    led_controller = PWMLedController(root=root, pin=LED_PIN)


    def on_closing():
        """Handles the application exit."""
        print("\nStopping PWM and cleaning up GPIO...")
        led_controller.stop()
        root.destroy()


    app = PWMControlGUI(
        root,
        title="Raspberry Pi PWM Control",
        pwm_callback=led_controller.change_duty_cycle,
        timer_callback=led_controller.set_brightness_with_timer,
        reset_callback=led_controller.reset,
        exit_callback=on_closing
    )

    led_controller.set_gui_app(app)
    root.protocol("WM_DELETE_WINDOW", on_closing)
    root.mainloop()