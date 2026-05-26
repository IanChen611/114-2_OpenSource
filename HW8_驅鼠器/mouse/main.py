from machine import Pin
from utime import sleep_us, sleep_ms, ticks_us, ticks_diff

TRIG = Pin(3, Pin.OUT)
ECHO = Pin(2, Pin.IN)
LED = Pin("LED", Pin.OUT)

TRIG.low()

# HC-SR04 最長測距約 4m，音速 340m/s，來回約 23ms，加一點 buffer
ECHO_TIMEOUT_US = 30000
CLOSE_CM = 30  # 幾公分以內才亮 LED，可自行調整


def measure_distance():
    TRIG.low()
    sleep_us(2)
    TRIG.high()
    sleep_us(10)
    TRIG.low()

    start = ticks_us()
    while ECHO.value() == 0:
        if ticks_diff(ticks_us(), start) > ECHO_TIMEOUT_US:
            return -1

    echo_start = ticks_us()
    while ECHO.value() == 1:
        if ticks_diff(ticks_us(), echo_start) > ECHO_TIMEOUT_US:
            return -1

    duration = ticks_diff(ticks_us(), echo_start)
    return duration / 58.8  # 換算成公分


while True:
    dist = measure_distance()
    if 0 < dist < CLOSE_CM:
        LED.on()
    else:
        LED.off()
    sleep_ms(20)
