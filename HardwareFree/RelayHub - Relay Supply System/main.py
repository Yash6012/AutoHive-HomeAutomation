# main.py (Updated)
from EmulatorGUI import GPIO
import tkinter as tk
from gui_tkinter import RelayControlApp

# --- GPIO Setup ---
# Try to import the real Raspberry Pi GPIO library.
# If it fails (i.e., you're not on a Pi), import the mock library.
try:
    import RPi.GPIO as GPIO

    print("Running on Raspberry Pi.")
except (ImportError, RuntimeError):
    print("Not running on Raspberry Pi. Using mock GPIO library.")
    from EmulatorGUI import GPIO

# Map relay numbers (from the GUI) to BCM GPIO pin numbers.
# Change these pin numbers to match your wiring.
RELAY_PINS = {
    1: 17,  # Relay 1 is connected to GPIO 17
    2: 27,  # Relay 2 is connected to GPIO 27
    3: 22,  # Relay 3 is connected to GPIO 22
    4: 23  # Relay 4 is connected to GPIO 23
}


def setup_gpio():
    """Sets up the GPIO pins as outputs."""
    GPIO.setmode(GPIO.BCM)  # Use Broadcom pin-numbering scheme
    for pin in RELAY_PINS.values():
        GPIO.setup(pin, GPIO.OUT)
        GPIO.output(pin, GPIO.LOW)  # Start with all relays off


def control_relay(relay_num, state):
    """Callback function to control a specific relay."""
    pin = RELAY_PINS.get(relay_num)
    if pin:
        if state == 'ON':
            GPIO.output(pin, GPIO.HIGH)
        else:  # 'OFF'
            GPIO.output(pin, GPIO.LOW)


# --- Main Application ---
if __name__ == "__main__":
    try:
        setup_gpio()

        # Create the main window
        root = tk.Tk()

        # Create an instance of the application, passing the GPIO control function
        app = RelayControlApp(root, relay_callback=control_relay)

        # Start the Tkinter event loop
        root.mainloop()

    finally:
        # This 'finally' block ensures that GPIO.cleanup() is called when the
        # program is closed, either normally or by an error.
        print("\nCleaning up GPIO...")
        GPIO.cleanup()
