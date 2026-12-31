# Circuitpython Button voorbeeld op Maker Pi 2040

# Maker Pi heeft buttons op het board op GP20 en GP21
# Er kan ook een externe knop aangesloten worden op de grove connectors

import digitalio
import board
import time
import neopixel

pixel = neopixel.NeoPixel(board.NEOPIXEL, 1)
pixel.brightness = 0.3
switch = digitalio.DigitalInOut(board.GP21)
switch.switch_to_input(pull=digitalio.Pull.UP)
# Or, after switch_to_input
switch.pull = digitalio.Pull.UP

while True:
    print(switch.value)
    if switch.value:
        pixel.fill((255, 0, 0))
    else:
        pixel.fill((0, 255, 0))
    time.sleep(0.1)




