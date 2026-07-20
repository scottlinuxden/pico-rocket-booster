import time
import random
from machine import Pin, PWM
from pimoroni import Button, RGBLED
from picographics import PicoGraphics, DISPLAY_PICO_DISPLAY_2

# Initialize 2.0 Display (320x240)
display = PicoGraphics(display=DISPLAY_PICO_DISPLAY_2)
display.set_font("sans")
display.set_thickness(2)

# Base Color Palette
BLACK = display.create_pen(0, 0, 0)
WHITE = display.create_pen(255, 255, 255)
RED = display.create_pen(255, 60, 60)
GREEN = display.create_pen(50, 255, 50)
ORANGE = display.create_pen(255, 140, 0)
SKY_BLUE = display.create_pen(0, 50, 200)    
GRAY = display.create_pen(100, 100, 100)     
LIGHT_GRAY = display.create_pen(160, 160, 160)
FIN_COLOR = display.create_pen(89, 140, 194)

# Extra Palette for Star Variants and Earth
BLUE_STAR = display.create_pen(100, 150, 255)
YELLOW_STAR = display.create_pen(255, 240, 150)
RED_STAR = display.create_pen(255, 100, 100)
EARTH_BLUE = display.create_pen(0, 80, 220)
EARTH_GREEN = display.create_pen(30, 160, 60)

# Store color variables in a list for random assignment
STAR_COLORS = [WHITE, BLUE_STAR, YELLOW_STAR, RED_STAR]

# Generate 40 stars with assigned color indices: [[x, y, color_pen], ...]
stars = []
for _ in range(40):
    x = random.randint(0, 320)
    y = random.randint(0, 240)
    color = random.choice(STAR_COLORS)
    stars.append([x, y, color])


def draw_screen(status_text, time_text, text_color, x_offset=0, y_offset=0):
    # print("draw_screen")
    display.set_pen(BLACK)
    display.clear()
    
    display.set_pen(WHITE)
    display.rectangle(2, 2, 316, 236)
    display.set_pen(BLACK)
    display.rectangle(5, 5, 310, 230)
    
    display.set_pen(text_color)
    print(f"draw_screen {status_text} {time_text} {text_color}")
    display.text(status_text, 15 + x_offset, 50 + y_offset, wordwrap=280, scale=1.5)
    display.set_pen(text_color)
    display.text(time_text, 30 + x_offset, 100 + y_offset, wordwrap=280, scale=1)
    display.update()


i = 15

# Timer
while i > 0:
    color = WHITE

    if i <= 10:
        color = RED

    mins, secs = divmod(i, 60)
    timer_str = "T- {:02d}:{:02d}".format(mins, secs)
    draw_screen("COUNTDOWN INITIATED", timer_str, color)
    i -= 1
    time.sleep(1)

# Liftoff
i = 3

while i > 0:
    draw_screen("LIFTOFF", "", GREEN, x_offset=60, y_offset=60)
    i -= 1
    time.sleep(1)



x = 100
y = 70

def draw_rocket(x, y, flame_state):
    if flame_state:
        display.set_pen(RED)
        display.triangle(x, y + 60, x - 12, y + 80, x + 12, y + 80)
        display.set_pen(ORANGE)
        display.triangle(x, y + 60, x - 6, y + 72, x + 6, y + 72)

    # left fin
    display.set_pen(WHITE)
    display.triangle(x - 14, y + 38, x - 36, y + 62, x - 12, y + 60)
    display.set_pen(FIN_COLOR)
    display.triangle(x - 12, y + 38, x - 36, y + 60, x - 12, y + 60)

    # right fin
    display.set_pen(WHITE)
    display.triangle(x + 14, y + 38, x + 36, y + 62, x + 12, y + 60)
    display.set_pen(FIN_COLOR)
    display.triangle(x + 12, y + 38, x + 36, y + 60, x + 12, y + 60)

    display.set_pen(WHITE)
    display.rectangle(x - 12, y + 15, 24, 45)

    # cockpit
    display.set_pen(RED)
    display.triangle(x, y, x - 15, y + 15, x + 14, y + 15)

    display.set_pen(SKY_BLUE)

    display.text("USA", x, y + 20, scale=0.5, angle=90)
    # display.circle(x, y + 30, 5)


def draw_earth(x, y, radius):
    display.set_pen(EARTH_BLUE)
    display.circle(x, y, radius)
    # Add a green landmass blob on Earth
    display.set_pen(EARTH_GREEN)
    display.circle(x , y - 20, int(radius * 0.35))


rocket_y = 140

earth_x = -40
earth_y = 240
earth_radius = 60
flame_toggle = True
shake_x = 0
shake_y = 0

i = 35

# Rocket Liftoff
while i > 0:
    display.set_pen(BLACK)
    display.clear()

    shake_x = random.randint(-4, 4)
    shake_y = random.randint(-3, 3)

    # 1. Background multi-colored stars scrolling down
    for star in stars:
        star[1] += 3  # Increase Y position (scroll down)
        if star[1] > 240:
            star[1] = 0
            star[0] = random.randint(0, 320)
            star[2] = random.choice(STAR_COLORS)  # Pick a new color for the fresh star

        display.set_pen(star[2])
        display.pixel(star[0] + shake_x, star[1] + shake_y)
            
        display.set_pen(star[2])
        display.pixel(star[0] + shake_x, star[1] + shake_y)

    draw_earth(320 // 2 + shake_x, int(earth_y) + shake_y, int(earth_radius))
    draw_rocket(320 // 2 + shake_x, rocket_y + shake_y, flame_toggle)

    i -= 1
    flame_toggle = not flame_toggle

    display.update()
    time.sleep(0.01)

# Flying Away
while rocket_y > 0:
    display.set_pen(BLACK)
    display.clear()

    # 1. Background multi-colored stars scrolling down
    for star in stars:
        star[1] += 3  # Increase Y position (scroll down)
        if star[1] > 240:
            star[1] = 0
            star[0] = random.randint(0, 320)
            star[2] = random.choice(STAR_COLORS)  # Pick a new color for the fresh star

        display.set_pen(star[2])
        display.pixel(star[0], star[1])
            
        display.set_pen(star[2])
        display.pixel(star[0], star[1])

    draw_earth(320 // 2, int(earth_y), int(earth_radius))
    draw_rocket(320 // 2, rocket_y, flame_toggle)

    rocket_y -= 2
    earth_y += 0.5
    earth_radius -= 0.5
    flame_toggle = not flame_toggle

    display.update()
    time.sleep(0.01)

# Earth is gone
while True:
    display.set_pen(BLACK)
    display.clear()

    # 1. Background multi-colored stars scrolling down
    for star in stars:
        star[1] += 3  # Increase Y position (scroll down)
        if star[1] > 240:
            star[1] = 0
            star[0] = random.randint(0, 320)
            star[2] = random.choice(STAR_COLORS)  # Pick a new color for the fresh star

        display.set_pen(star[2])
        display.pixel(star[0], star[1])
            
        display.set_pen(star[2])
        display.pixel(star[0], star[1])

    draw_earth(320 // 2, int(earth_y), int(earth_radius))
    draw_rocket(320 // 2, rocket_y, flame_toggle)

    if rocket_y < 90 and earth_radius <= 30:
        rocket_y += 2

    earth_y += 0.5
    earth_radius -= 0.5
    flame_toggle = not flame_toggle

    display.update()
    time.sleep(0.01)