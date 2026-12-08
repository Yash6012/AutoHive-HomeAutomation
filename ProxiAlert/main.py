import RPi.GPIO as GPIO
import time
import threading
from gui_tkinter import SecurityGUI
from smtp_alert import send_alert
import tkinter as tk
from ultrasonic import measure_distance as measure_ultrasonic_distance

# Pin configuration
TRIG = 23
ECHO = 24
BUZZER = 18

GPIO.setmode(GPIO.BCM)
GPIO.setup(TRIG, GPIO.OUT)
GPIO.setup(ECHO, GPIO.IN)
GPIO.setup(BUZZER, GPIO.OUT)

armed = False
alert_sent = False

def trigger_sensor():
    GPIO.output(TRIG, True)
    time.sleep(0.00001)
    GPIO.output(TRIG, False)


def measure_distance():
    return measure_ultrasonic_distance(lambda: GPIO.input(ECHO), trigger_sensor)


def monitor(gui, stop_event):
    global armed, alert_sent

    base_distance = None
    while not stop_event.is_set() and base_distance is None:
        try:
            base_distance = measure_distance()
        except TimeoutError:
            gui.post_sensor_error("Distance: sensor timeout")
            if stop_event.wait(0.5):
                return

    if base_distance is None:
        return

    print(f"Base distance: {base_distance} cm")
    try:
        while not stop_event.is_set():
            try:
                dist = measure_distance()
            except TimeoutError:
                gui.post_sensor_error("Distance: sensor timeout")
            else:
                gui.post_distance(dist)
                if armed and not alert_sent and dist > base_distance + 5:
                    GPIO.output(BUZZER, True)
                    send_alert()
                    alert_sent = True
                    if stop_event.wait(5):
                        break
                    GPIO.output(BUZZER, False)

            if stop_event.wait(0.5):
                break
    finally:
        GPIO.output(BUZZER, False)

def toggle_arm(state):
    global armed, alert_sent
    armed = state
    alert_sent = False
    GPIO.output(BUZZER, False)
    print("System Armed" if armed else "System Disarmed")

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
    gui = SecurityGUI(root, toggle_arm, exit_app)
    root.protocol("WM_DELETE_WINDOW", exit_app)
    monitor_thread = threading.Thread(target=monitor, args=(gui, stop_event))
    monitor_thread.start()
    root.mainloop()
