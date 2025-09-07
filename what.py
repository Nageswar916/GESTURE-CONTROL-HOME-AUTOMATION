import pyfirmata

comport = 'COM16'
board = pyfirmata.Arduino(comport)

# Define the pins for the LEDs
led_pins = [board.get_pin(f'd:{pin}:o') for pin in [10, 9, 12, 11, 13]]

def led(total):
    # Turn off all LEDs first
    for led in led_pins:
        led.write(0)

    # Turn on the appropriate number of LEDs
    for i in range(min(total, len(led_pins))):
        led_pins[i].write(1)