import time
import random
from machine import Pin, PWM
from pimoroni import Button, RGBLED
from picographics import PicoGraphics, DISPLAY_PICO_DISPLAY_2

# Initialize 2.0 Display (320x240)
display = PicoGraphics(display=DISPLAY_PICO_DISPLAY_2)
display.set_font("sans")

# Base Color Palette
BLACK = display.create_pen(0, 0, 0)
WHITE = display.create_pen(255, 255, 255)
RED = display.create_pen(255, 60, 60)
GREEN = display.create_pen(50, 255, 50)
ORANGE = display.create_pen(255, 140, 0)
SKY_BLUE = display.create_pen(0, 10, 35)    
GRAY = display.create_pen(100, 100, 100)     
LIGHT_GRAY = display.create_pen(160, 160, 160)

# Extra Palette for Star Variants and Earth
BLUE_STAR = display.create_pen(100, 150, 255)
YELLOW_STAR = display.create_pen(255, 240, 150)
RED_STAR = display.create_pen(255, 100, 100)
EARTH_BLUE = display.create_pen(0, 80, 220)
EARTH_GREEN = display.create_pen(30, 160, 60)

# Store color variables in a list for random assignment
STAR_COLORS = [WHITE, BLUE_STAR, YELLOW_STAR, RED_STAR]

def draw_screen(status_text, time_text, text_color):
    # print("draw_screen")
    display.set_pen(BLACK)
    display.clear()
    
    display.set_pen(text_color)
    display.rectangle(2, 2, 316, 236)
    display.set_pen(BLACK)
    display.rectangle(5, 5, 310, 230)
    
    display.set_pen(WHITE)
    print(f"draw_screen {status_text} {time_text} {text_color}")
    display.text(status_text, 15, 50, wordwrap=280, scale=1.5)
    display.set_pen(text_color)
    display.text(time_text, 30, 100, wordwrap=280, scale=1)
    display.update()
    
# def draw_rocket(x, y, flame_state):
#     """Draws an upscaled retro rocket."""

#     print("draw_rocket")
#     if flame_state:
#         display.set_pen(RED)
#         display.triangle(x, y + 60, x - 12, y + 80, x + 12, y + 80)
#         display.set_pen(ORANGE)
#         display.triangle(x, y + 60, x - 6, y + 72, x + 6, y + 72)
    
#     display.set_pen(RED)
#     display.triangle(x - 12, y + 40, x - 24, y + 60, x - 12, y + 60)
#     display.triangle(x + 12, y + 40, x + 24, y + 60, x + 12, y + 60)
    
#     display.set_pen(WHITE)
#     display.rectangle(x - 12, y + 15, 24, 45)
    
#     display.set_pen(RED)
#     display.triangle(x, y, x - 12, y + 15, x + 12, y + 15)
    
#     display.set_pen(SKY_BLUE)
#     display.circle(x, y + 30, 5)

# # --- STEP 1: HOLD STATE ---
# led.set_rgb(150, 50, 0)
# while not button_a.is_pressed:
#     draw_screen("LAUNCH HOLD", "T- 01:00", ORANGE)
#     time.sleep(0.1)

# print("the a button was pressed!")

# --- STEP 2: COUNTDOWN ACTIVE ---
i = 60

while i > 0:
    draw_screen("COUNTDOWN INITIATED", f"T-{i} Seconds", WHITE)
    i -= 1
    time.sleep(1)

# Final deep space layout
display.set_pen(BLACK)
display.clear()
display.set_pen(WHITE)
display.text("ORBIT ACHIEVED", 35, 100, scale=4)
display.update()
