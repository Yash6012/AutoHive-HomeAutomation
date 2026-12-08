import RPi.GPIO as GPIO
import time
import tkinter as tk

# GPIO setup
LDR_PIN = 17       # GPIO pin connected to LDR (via voltage divider)
RELAY_PIN = 27     # GPIO pin connected to Relay
GPIO.setmode(GPIO.BCM)
GPIO.setup(LDR_PIN, GPIO.IN)
GPIO.setup(RELAY_PIN, GPIO.OUT)

# Tkinter GUI setup
root = tk.Tk()
root.title("LDR Light Control")
status_label = tk.Label(root, text="Initializing...", font=("Arial", 18))
status_label.pack(padx=20, pady=20)

def update_status():
    if GPIO.input(LDR_PIN):
        GPIO.output(RELAY_PIN, GPIO.LOW)  # Turn OFF light
        status_label.config(text="Light OFF (Ambient detected)")
    else:
        GPIO.output(RELAY_PIN, GPIO.HIGH)  # Turn ON light
        status_label.config(text="Light ON (Dark detected)")
    root.after(500, update_status)  # Update every 0.5s

try:
    update_status()
    root.mainloop()
finally:
    GPIO.cleanup()
