import time
import random
from machine import Pin, PWM
from pimoroni import Button, RGBLED
from picographics import PicoGraphics, DISPLAY_PICO_DISPLAY_2

# Initialize 2.0 Display (320x240)
display = PicoGraphics(display=DISPLAY_PICO_DISPLAY_2)
display.set_font("sans")

button_a = Button(12)
led = RGBLED(6, 7, 8)
buzzer = PWM(Pin(18))
buzzer.duty_u16(0)

def tone(frequency, duration):
    if frequency == 0:
        buzzer.duty_u16(0)
        time.sleep(duration)
    else:
        buzzer.freq(frequency)
        buzzer.duty_u16(32768)
        time.sleep(duration)
        buzzer.duty_u16(0)

print("test")

tone(1000, 0.1)
time.sleep(0.8)