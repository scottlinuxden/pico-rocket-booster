import time
from picographics import PicoGraphics, DISPLAY_PICO_DISPLAY_2

# Initialize the 2.0" Pico Display Pack
display = PicoGraphics(display=DISPLAY_PICO_DISPLAY_2)

# Set the screen backlight brightness (0.0 to 1.0)
display.set_backlight(0.8)

# Create color pens using RGB values (Red, Green, Blue)
BLACK = display.create_pen(0, 0, 0)
WHITE = display.create_pen(255, 255, 255)

# 1. Clear the screen with a background color
display.set_pen(BLACK)
display.clear()

# 2. Configure text styling
display.set_pen(WHITE)
display.set_font("sans")       # Use vector fonts like 'sans' or 'serif'

time.sleep(0.1)

# 3. Draw the text to the screen buffer
# Arguments: display.text("Your String", x, y, wordwrap_width, scale)
display.text("Hello World", 20, 100, 300, scale=1.5)

# 4. Push changes from the buffer to the physical screen
display.update()
