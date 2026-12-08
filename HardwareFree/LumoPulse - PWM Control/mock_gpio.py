# mock_sensors.py
# A dummy library to simulate RPi.GPIO for development on non-Pi machines.

# --- Constants ---
BOARD = 10
BCM = 11
OUT = 1
HIGH = 1
LOW = 0

# --- Functions ---
def setwarnings(flag):
    """(NEW) Simulates setting the GPIO warnings on or off."""
    print(f"[GPIO MOCK] Set warnings to {flag}")

def setmode(mode):
    """Simulates setting the pin numbering mode."""
    mode_str = "BOARD" if mode == BOARD else "BCM"
    print(f"[GPIO MOCK] Set mode to {mode_str}")

def setup(pin, mode):
    """Simulates setting up a GPIO pin."""
    print(f"[GPIO MOCK] Setup pin {pin} as an output")

def output(pin, state):
    """Simulates setting a pin to HIGH or LOW."""
    state_str = "HIGH" if state == HIGH else "LOW"
    print(f"[GPIO MOCK] Set pin {pin} to {state_str}")

def cleanup():
    """Simulates cleaning up the GPIO pins."""
    print(f"[GPIO MOCK] Cleanup complete. All pins reset.")

# Add a dummy PWM class to prevent other errors
class PWM:
    def __init__(self, pin, frequency):
        print(f"[GPIO MOCK] PWM created on pin {pin} with frequency {frequency} Hz")

    def start(self, duty_cycle):
        print(f"[GPIO MOCK] PWM started with duty cycle {duty_cycle}%")

    def ChangeDutyCycle(self, duty_cycle):
        # This function is called rapidly, so we can keep its output minimal
        pass

    def stop(self):
        print("[GPIO MOCK] PWM stopped")