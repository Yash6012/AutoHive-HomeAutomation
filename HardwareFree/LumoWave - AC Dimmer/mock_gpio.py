# mock_sensors.py
# A dummy library to simulate RPi.GPIO for development on non-Pi machines.

# --- Constants ---
BCM = 11
BOARD = 10
OUT = 1
IN = 2          # <-- ADD THIS LINE
HIGH = 1
LOW = 0
PUD_UP = 22
RISING = 31

# --- Functions ---
def setwarnings(flag):
    """Simulates setting GPIO warnings."""
    print(f"[GPIO MOCK] Set warnings to: {flag}")

def setmode(mode):
    """Simulates setting the pin numbering mode."""
    mode_str = "BCM" if mode == BCM else "BOARD"
    print(f"[GPIO MOCK] Mode set to {mode_str}")

def setup(pin, mode, pull_up_down=None):
    """Simulates setting up a GPIO pin."""
    direction = "OUT" if mode == OUT else "IN"
    pud_str = ""
    if pull_up_down == PUD_UP:
        pud_str = " (Pull-up enabled)"
    print(f"[GPIO MOCK] Setup pin {pin} as {direction}{pud_str}")

def output(pin, state):
    """Simulates setting a pin to HIGH or LOW. (Output suppressed to avoid spam)"""
    pass

def add_event_detect(pin, edge, callback):
    """Simulates adding an interrupt."""
    edge_str = "RISING" if edge == RISING else "UNKNOWN"
    print(f"[GPIO MOCK] Attached interrupt to pin {pin} on {edge_str} edge.")

def cleanup():
    """Simulates cleaning up the GPIO pins."""
    print("[GPIO MOCK] Cleanup complete. All pins reset.")

