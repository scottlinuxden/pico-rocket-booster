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

# Generate 40 stars with assigned color indices: [[x, y, color_pen], ...]
stars = []
for _ in range(40):
    x = random.randint(0, 320)
    y = random.randint(0, 240)
    color = random.choice(STAR_COLORS)
    stars.append([x, y, color])

def tone(frequency, duration):
    if frequency == 0:
        buzzer.duty_u16(0)
        time.sleep(duration)
    else:
        buzzer.freq(frequency)
        buzzer.duty_u16(32768)
        time.sleep(duration)
        buzzer.duty_u16(0)

def draw_screen(status_text, time_text, text_color):
    display.set_pen(BLACK)
    display.clear()
    
    display.set_pen(text_color)
    display.rectangle(2, 2, 316, 236)
    display.set_pen(BLACK)
    display.rectangle(5, 5, 310, 230)
    
    display.set_pen(WHITE)
    display.text(status_text, 25, 40, wordwrap=280, scale=4)
    display.set_pen(text_color)
    display.text(time_text, 25, 110, wordwrap=280, scale=7)
    display.update()

def draw_rocket(x, y, flame_state):
    """Draws an upscaled retro rocket."""
    # if flame_state:
    #     display.set_pen(RED)
    #     display.triangle(x, y + 60, x - 12, y + 80, x + 12, y + 80)
    #     display.set_pen(ORANGE)
    #     display.triangle(x, y + 60, x - 6, y + 72, x + 6, y + 72)
    
    display.set_pen(RED)
    display.triangle(x - 12, y + 40, x - 24, y + 60, x - 12, y + 60)
    display.triangle(x + 12, y + 40, x + 24, y + 60, x + 12, y + 60)
    
    display.set_pen(WHITE)
    display.rectangle(x - 12, y + 15, 24, 45)
    
    display.set_pen(RED)
    display.triangle(x, y, x - 12, y + 15, x + 12, y + 15)
    
    display.set_pen(SKY_BLUE)
    display.circle(x, y + 30, 5)

# --- STEP 1: HOLD STATE ---
led.set_rgb(150, 50, 0)
while not button_a.is_pressed:
    draw_screen("LAUNCH HOLD", "T- 01:00", ORANGE)
    time.sleep(0.1)

# --- STEP 2: COUNTDOWN ACTIVE ---
total_seconds = 60
while total_seconds >= 0:
    mins, secs = divmod(total_seconds, 60)
    timer_str = "T- {:02d}:{:02d}".format(mins, secs)
    
    led.set_rgb(200, 0, 0)
    draw_screen("COUNTDOWN ACTIVE", timer_str, RED)
    
    if total_seconds > 10:
        tone(1000, 0.1)
        led.set_rgb(0, 0, 0)
        time.sleep(0.9)
    elif total_seconds <= 10 and total_seconds > 0:
        tone(2000, 0.25)
        led.set_rgb(0, 0, 0)
        time.sleep(0.75)
    else:
        pass
    total_seconds -= 1

# --- STEP 3: ANIMATED ROCKET LIFTOFF WITH SHAKE ---
led.set_rgb(0, 255, 0)
buzzer.freq(400)
buzzer.duty_u16(32768)

rocket_x_base = 160
rocket_y = 120
flame_toggle = True
smoke_radius = 5

# Earth starting position in lower-left corner
earth_x = -40
earth_y = 280
earth_radius = 120

while rocket_y > -90:
    if rocket_y > 30:
        shake_x = random.randint(-4, 4)
        shake_y = random.randint(-3, 3)
    else:
        shake_x = 0
        shake_y = 0

    display.set_pen(SKY_BLUE)
    display.clear()
    
    # 1. Background multi-colored stars scrolling down
    for star in stars:
        star[1] += 3  # Increase Y position (scroll down)
        if star[1] > 240:
            star[1] = 0
            star[0] = random.randint(0, 320)
            star[2] = random.choice(STAR_COLORS)  # Pick a new color for the fresh star
            
        display.set_pen(star[2])
        display.pixel(star[0] + shake_x, star[1] + shake_y)
    
    # 2. Draw curved Earth panning downward as the rocket climbs
    display.set_pen(EARTH_BLUE)
    display.circle(earth_x + shake_x, earth_y + shake_y, earth_radius)
    # Add a green landmass blob on Earth
    display.set_pen(EARTH_GREEN)
    display.circle(earth_x + 40 + shake_x, earth_y - 20 + shake_y, int(earth_radius * 0.5))
    
    # 3. Billowing smoke at bottom edge
    if smoke_radius < 120:
        smoke_radius += 2.0
        
    display.set_pen(GRAY)
    display.circle(80 + shake_x, 240 + shake_y, int(smoke_radius))
    display.circle(240 + shake_x, 240 + shake_y, int(smoke_radius))
    display.set_pen(LIGHT_GRAY)
    display.circle(160 + shake_x, 240 + shake_y, int(smoke_radius * 0.85))
    
    # 4. Large UI Text
    display.set_pen(GREEN)
    display.text("LIFTOFF!", 85 + shake_x, 20 + shake_y, scale=5)
    
    # 5. Rocket Sprite
    draw_rocket(rocket_x_base + shake_x, rocket_y + shake_y, flame_toggle)
    
    display.update()
    
    # Updates for next frame
    rocket_y -= 3                  
    earth_y += 1                  # Earth slowly pans down out of frame
    flame_toggle = not flame_toggle  
    time.sleep(0.03)

buzzer.duty_u16(0)
led.set_rgb(0, 100, 0)

# Final deep space layout
display.set_pen(BLACK)
display.clear()
display.set_pen(WHITE)
display.text("ORBIT ACHIEVED", 35, 100, scale=4)
display.update()
