import speech_recognition as sr
from pyfirmata import Arduino, SERVO, util
from time import sleep

# Initialize the recognizer
r = sr.Recognizer()

# Set up the microphone
mic = sr.Microphone(device_index=1)

# Set up the Arduino board and pin
port = 'COM16'  # Change this to your Arduino port
pin = 10
board = Arduino(port)
board.digital[pin].mode = SERVO

# Function to rotate the servo
def rotate(pin, angle):
    board.digital[pin].write(angle)
    sleep(0.015)

# Main loop to listen for commands
with mic as source:
    r.adjust_for_ambient_noise(source)
    print("Listening...")

    while True:
        try:
            audio = r.listen(source)
            command = r.recognize_google(audio).lower()  # Convert to lowercase for comparison
            
            if command == 'switch on':
                print("Switch is on")
                for i in range(0, 45):
                    rotate(pin, i)

            elif command == 'led is on':
                print("LED is on")
                # Here you can add code to turn on the LED
                # Assuming you have an LED connected to a different pin, e.g., pin 11
                led_pin = 11  # Change this to your LED pin
                board.digital[led_pin].write(1)  # Turn on the LED

            else:
                print("Received command:", command)

        except sr.UnknownValueError:
            print("No audio understood")
        except sr.RequestError as e:
            print(f"Could not request results from Google Speech Recognition service; {e}")
        except KeyboardInterrupt:
            print("Exiting...")
            break  # Exit the loop gracefully