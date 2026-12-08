import RPi.GPIO as GPIO
import time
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

def monitor_motion(gui, stop_event):
    global motion_detected, last_motion_time, relay_on
    print("Motion sensor active...")

    try:
        while not stop_event.is_set():
            motion = GPIO.input(PIR_PIN)
            if motion:
                if not relay_on:
                    GPIO.output(RELAY_PIN, True)
                    relay_on = True
                    gui.post_status("Motion Detected", True)
                    print("Motion Detected → Light ON")
                last_motion_time = time.monotonic()
            else:
                if relay_on and time.monotonic() - last_motion_time > 10:
                    GPIO.output(RELAY_PIN, False)
                    relay_on = False
                    gui.post_status("No Motion", False)
                    print("No motion → Light OFF")
            stop_event.wait(0.5)
    finally:
        GPIO.output(RELAY_PIN, False)
        relay_on = False
        gui.post_status("No Motion", False)

if __name__ == "__main__":
    stop_event = threading.Event()
    monitor_thread = None

    def exit_app():
        if stop_event.is_set():
            return
        print("Exiting system safely...")
        stop_event.set()

        def finish_shutdown():
            if monitor_thread.is_alive():
                root.after(50, finish_shutdown)
                return
            GPIO.cleanup()
            root.destroy()

        finish_shutdown()

    root = tk.Tk()
    gui = MotionGUI(root, exit_app)
    root.protocol("WM_DELETE_WINDOW", exit_app)
    monitor_thread = threading.Thread(target=monitor_motion, args=(gui, stop_event))
    monitor_thread.start()
    root.mainloop()
