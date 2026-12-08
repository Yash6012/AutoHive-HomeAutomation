import time


def measure_distance(read_echo, trigger, timeout=0.03, clock=time.monotonic):
    trigger()
    deadline = clock() + timeout

    while read_echo() == 0:
        if clock() >= deadline:
            raise TimeoutError("Ultrasonic echo did not start before timeout")

    if clock() >= deadline:
        raise TimeoutError("Ultrasonic echo did not start before timeout")

    pulse_start = clock()
    while read_echo() == 1:
        if clock() >= deadline:
            raise TimeoutError("Ultrasonic echo did not end before timeout")

    if clock() >= deadline:
        raise TimeoutError("Ultrasonic echo did not end before timeout")

    pulse_end = clock()
    return (pulse_end - pulse_start) * 34300 / 2