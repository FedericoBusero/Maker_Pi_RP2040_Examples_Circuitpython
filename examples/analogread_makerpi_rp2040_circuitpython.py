# Circuitpython analogread voorbeeld voor Maker Pi 2040

import time
import board
from analogio import AnalogIn

# Analoge pinnen op Maker Pi RP2040 grove connectors:
#	ADC0	GP26	Grove 5
#	ADC1	GP27	Grove 6
#	ADC2	GP28	Grove 7

analog_in = AnalogIn(board.GP28) 

def get_voltage(pin):
    return (pin.value * 3.3) / 65536
 
while True:
    print("Voltage: ", get_voltage(analog_in))
    time.sleep(0.1)
