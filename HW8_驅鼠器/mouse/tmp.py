from machine import Pin
from utime import sleep_us, sleep_ms


TRIG = Pin(3, Pin.OUT)

TRIG.low()


def emit_ultrasonic_burst():
    TRIG.low()
    sleep_us(2)
    TRIG.high()
    sleep_us(10)
    TRIG.low()


while True:
    emit_ultrasonic_burst()
    sleep_ms(20)
