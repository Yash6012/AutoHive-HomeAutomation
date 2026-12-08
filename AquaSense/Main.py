# Libraries
import RPi.GPIO as GPIO
import gpiozero
import time
import subprocess
from ultrasonic import measure_distance as measure_ultrasonic_distance

# GPIO Mode (BOARD / BCM)
GPIO.setmode(GPIO.BCM)
led_r = gpiozero.LED(17)
led_g = gpiozero.LED(27)
led_b = gpiozero.LED(22)

# led's = ABCDEFG
Aled = gpiozero.LED(0)
Bled = gpiozero.LED(5)
Cled = gpiozero.LED(10)
Dled = gpiozero.LED(9)
Eled = gpiozero.LED(11)
Fled = gpiozero.LED(13)
Gled = gpiozero.LED(6)
zeled = gpiozero.LED(4)
zled = gpiozero.LED(3)

# Display encodings
s0 = [1, 1, 1, 1, 1, 1, 0]
s1 = [0, 1, 1, 0, 0, 0, 0]
s2 = [1, 1, 0, 1, 1, 0, 1]
s3 = [1, 1, 1, 1, 0, 0, 1]
s4 = [0, 1, 1, 0, 0, 1, 1]
s5 = [1, 0, 1, 1, 0, 1, 1]
s6 = [1, 0, 1, 1, 1, 1, 1]
s7 = [1, 1, 1, 0, 0, 0, 0]
s8 = [1, 1, 1, 1, 1, 1, 1]
s9 = [1, 1, 1, 1, 0, 1, 1]
# List of led
led = [Aled, Bled, Cled, Dled, Eled, Fled, Gled]
# Tank Size
tank_size = 100


def play(s):
    for i in range(7):
        if s[i] == 1:
            led[i].off()
            zeled.off()
            zled.off()


def res():
    for i in range(7):
        led[i].on()
        zeled.on()
        zled.on()


def chk():
    print("LED Check")
    led_r.on()
    led_g.on()
    led_b.on()
    time.sleep(0.5)
    led_r.off()
    led_g.off()
    led_b.off()
    print("Display Check")
    for i in range(7):
        led[i].off()
        zeled.off()
        zled.off()


# led Functions
def led_blink(d):
    if d >= 66:
        led_r.on()
        time.sleep(1)
        led_r.off()
    elif 65 >= d >= 33:
        led_g.on()
        time.sleep(1)
        led_g.off()
    elif 1 <= d <= 32:
        led_b.on()
        time.sleep(1)
        led_b.off()


# set GPIO Pins
GPIO_TRIGGER = 18
GPIO_ECHO = 24

# set GPIO direction (IN / OUT)
GPIO.setup(GPIO_TRIGGER, GPIO.OUT)
GPIO.setup(GPIO_ECHO, GPIO.IN)


def trigger_sensor():
    GPIO.output(GPIO_TRIGGER, True)
    time.sleep(0.00001)
    GPIO.output(GPIO_TRIGGER, False)

def distance():
    measured_distance = measure_ultrasonic_distance(
        lambda: GPIO.input(GPIO_ECHO), trigger_sensor
    )

    if measured_distance >= (tank_size + 10):
        return tank_size
    else:
        return measured_distance


def percent(d):
    p = (int(d) / 100) * 100
    print(p)
    x = 100 - p
    z = (int(x)) // 10 % 10
    if p <= 100:
        if z == 1:
            play(s1)
            time.sleep(0.7)
            res()
        elif z == 2:
            play(s2)
            time.sleep(0.7)
            res()
        elif z == 3:
            play(s3)
            time.sleep(0.7)
            res()
        elif z == 4:
            play(s4)
            time.sleep(0.7)
            res()
        elif z == 5:
            play(s5)
            time.sleep(0.7)
            res()
        elif z == 6:
            play(s6)
            time.sleep(0.7)
            res()
        elif z == 7:
            play(s7)
            time.sleep(0.7)
            res()
        elif z == 8:
            play(s8)
            time.sleep(0.7)
            res()
        elif z == 9:
            play(s9)
            time.sleep(0.7)
            res()
        elif z == 0:
            play(s0)
            time.sleep(0.7)
            res()
    else:
        play(s0)
        time.sleep(0.7)
        res()


if __name__ == '__main__':
    try:
        print("Program Initialized")
        print("Testing all the components")
        # Checking the components
        chk()
        time.sleep(0.5)
        # Resetting all components
        res()
        while True:
            time.sleep(0.3)
            try:
                dist = distance()
            except TimeoutError as error:
                print(f"Ultrasonic sensor timeout: {error}")
                continue
            print("Measured Distance = %.2f cm" % dist)
            percent(dist)
            led_blink(dist)
            time.sleep(2)

        # Reset by pressing CTRL + C
    except KeyboardInterrupt:
        print("Measurement stopped by User")
        GPIO.cleanup()
