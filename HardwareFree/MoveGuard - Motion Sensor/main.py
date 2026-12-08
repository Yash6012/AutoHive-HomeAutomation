# import RPi.GPIO as GPIO
import time
from EmulatorGUI import GPIO
import threading
import tkinter as tk
from gui_tkinter import MotionGUI

# Pin Configuration
PIR_PIN = 17
RELAY_PIN = 27

GPIO.setmode(GPIO.BCM)
GPIO.setup(PIR_PIN, GPIO.IN)
GPIO.setup(RELAY_PIN, GPIO.OUT)

motion_detected = False
last_motion_time = 0
relay_on = False

def monitor_motion(gui):
    global motion_detected, last_motion_time, relay_on
    print("Motion sensor active...")

    while True:
        motion = GPIO.input(PIR_PIN)
        if motion:
            if not relay_on:
                GPIO.output(RELAY_PIN, True)
                relay_on = True
                gui.update_status("Motion Detected", True)
                print("Motion Detected → Light ON")
            last_motion_time = time.time()
        else:
            # Turn off after 10 seconds of inactivity
            if relay_on and time.time() - last_motion_time > 10:
                GPIO.output(RELAY_PIN, False)
                relay_on = False
                gui.update_status("No Motion", False)
                print("No motion → Light OFF")
        time.sleep(0.5)

if __name__ == "__main__":
    def exit_app():
        print("Exiting system safely...")
        GPIO.cleanup()
        root.destroy()

    root = tk.Tk()
    gui = MotionGUI(root, exit_app)
    threading.Thread(target=monitor_motion, args=(gui,), daemon=True).start()
    root.mainloop()
