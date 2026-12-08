from EmulatorGUI import GPIO
# import RPi.GPIO as GPIO
import time
import threading
from gui_tkinter import SecurityGUI
from smtp_alert import send_alert
import tkinter as tk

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

def measure_distance():
    GPIO.output(TRIG, True)
    time.sleep(0.00001)
    GPIO.output(TRIG, False)
    while GPIO.input(ECHO) == 0:
        pulse_start = time.time()
    while GPIO.input(ECHO) == 1:
        pulse_end = time.time()
    duration = pulse_end - pulse_start
    distance = duration * 17150
    return round(distance, 2)

def monitor(gui):
    global armed, alert_sent
    base_distance = measure_distance()
    print(f"Base distance: {base_distance} cm")
    while True:
        dist = measure_distance()
        gui.update_distance(dist)
        if armed and not alert_sent and dist > base_distance + 5:
            GPIO.output(BUZZER, True)
            send_alert()
            alert_sent = True
            time.sleep(5)
            GPIO.output(BUZZER, False)
        time.sleep(0.5)

def toggle_arm(state):
    global armed, alert_sent
    armed = state
    alert_sent = False
    GPIO.output(BUZZER, False)
    print("System Armed" if armed else "System Disarmed")

if __name__ == "__main__":
    def exit_app():
        print("Exiting system safely...")
        GPIO.cleanup()
        root.destroy()

    root = tk.Tk()
    gui = SecurityGUI(root, toggle_arm, exit_app)
    threading.Thread(target=monitor, args=(gui,), daemon=True).start()
    root.mainloop()
