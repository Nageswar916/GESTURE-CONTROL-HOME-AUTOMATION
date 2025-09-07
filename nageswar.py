import pyfirmata
import time

comport='COM16'

board=pyfirmata.Arduino(comport)

led_1=board.get_pin('d:13:o')
led_2=board.get_pin('d:12:o')
led_3=board.get_pin('d:11:o')
led_4=board.get_pin('d:10:o')
led_5=board.get_pin('d:9:o')

def led(total):
    leds = [led_1, led_2, led_3, led_4, led_5]
    for i in range(5):
        leds[i].write(1 if i < total else 0)

def setup():
    print("Setup Complete")
    led_1.write(0)
    led_2.write(0)
    led_3.write(0)
    led_4.write(0)
    led_5.write(0)

def main():
    setup()
    while True:
        try:
            led(5)
            time.sleep(1)
            led(4)
            time.sleep(1)
            led(3)
            time.sleep(1)
            led(2)
            time.sleep(1)
            led(1)
            time.sleep(1)
            led(0)
            time.sleep(1)
        except KeyboardInterrupt:
            print("Exiting...")
            led(0)
            break
        except Exception as e:
            print("Error:", e)

if __name__ == "__main__":
    main()