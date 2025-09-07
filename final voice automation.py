import speech_recognition as sr
from pyfirmata import Arduino, SERVO, util
from time import sleep
import pyttsx3  # Import the text-to-speech library

# Initialize the recognizer and text-to-speech engine
r = sr.Recognizer()
mic = sr.Microphone(device_index=1)  # Change this to your microphone index
port = 'COM16'  # Change this to your Arduino port
servo_pin = 5  # Pin for the servo motor
led1_pin = 8   # Pin for the first LED (Study Lamp)
led2_pin = 9  # Pin for the second LED (Kitchen Bulb)
led3_pin = 10 # Pin for the third LED (Bedroom Light)
led4_pin = 11  # Pin for the fourth LED (Front Gate Light)
led5_pin = 13  # Pin for the fifth LED (Socket)

# Initialize the Arduino board
board = Arduino(port)
board.digital[servo_pin].mode = SERVO

# Initialize the text-to-speech engine
engine = pyttsx3.init()

def rotate(pin, angle):
    board.digital[pin].write(angle)
    sleep(0.015)

def speak(text):
    engine.say(text)  # Queue the text to be spoken
    engine.runAndWait()  # Wait until the speech is finished

# Set up the LED pins
board.digital[led1_pin].mode = 1  # Set LED pin mode to OUTPUT
board.digital[led2_pin].mode = 1  # Set LED pin mode to OUTPUT
board.digital[led3_pin].mode = 1  # Set LED pin mode to OUTPUT
board.digital[led4_pin].mode = 1  # Set LED pin mode to OUTPUT
board.digital[led5_pin].mode = 1  # Set LED pin mode to OUTPUT

with mic as source:
    r.adjust_for_ambient_noise(source)
    print("Listening...")

    while True:
        try:
            audio = r.listen(source)
            command = r.recognize_google(audio).lower()  # Convert to lowercase for comparison
            print("You said:", command)  # Print the recognized command

            if command == 'rotate 180 degrees':
                print("Rotating to 180 degrees")
                speak("Rotating to 180 degrees")  # Provide audio feedback
                for i in range(0, 180):  # Rotate from 0 to 180 degrees
                    rotate(servo_pin, i)

            elif command == 'rotate 90 degrees':
                print("Rotating to 90 degrees")
                speak("Rotating to 90 degrees")  # Provide audio feedback
                for i in range(0, 90):  # Rotate from 0 to 90 degrees
                    rotate(servo_pin, i)

            elif command == 'lamp on':
                print("Study lamp is on")
                speak("Study lamp is on")  # Provide audio feedback
                board.digital[led1_pin].write(1)  # Turn on LED one

            elif command == 'lamp of':
                print("Study lamp is off")
                speak("Study lamp is off")  # Provide audio feedback
                board.digital[led1_pin].write(0)  # Turn off LED one

            elif command == 'led on':
                print("lamp of")
                speak("Kitchen bulb is on")  # Provide audio feedback
                board.digital[led2_pin].write(1)  # Turn on LED two

            elif command == 'led off':
                print("Kitchen bulb is off")
                speak("Kitchen bulb is off")  # Provide audio feedback
                board.digital[led2_pin].write(0)  # Turn off LED two

            elif command == 'five':
                print("Bedroom light is on")
                speak("Bedroom light is on")  # Provide audio feedback
                board.digital[led3_pin].write(1)  # Turn on LED three

            elif command == 'six':
                print("Bedroom light is off")
                speak("Bedroom light is off")  # Provide audio feedback
                board.digital[led3_pin].write(0)  # Turn off LED three

            elif command == 'seven':
                print("Front gate light is on")
                speak("Front gate light is on")  # Provide audio feedback
                board.digital[led4_pin].write(1)  # Turn on LED four

            elif command == 'eight':
                print("Front gate light is off")
                speak("Front gate light is off")  # Provide audio feedback
                board.digital[led4_pin].write(0)  # Turn off LED four

            elif command == 'nine':
                print("Socket is on")
                speak("Socket is on")  # Provide audio feedback
                board.digital[led5_pin].write(1)  # Turn on LED five

            elif command == 'ten':
                print("Socket is off")
                speak("Socket is off")  # Provide audio feedback
                board.digital[led5_pin].write(0)  # Turn off LED five

            else:
                print("unrecognised command")
                speak("unrecognised command")  # Provide audio feedback for unrecognized commands

        except sr.UnknownValueError:
            print("No audio understood")
            speak("No audio understood")  # Provide audio feedback for no audio
        except sr.RequestError as e:
            print(f"Could not request results from Google Speech Recognition service; {e}")
            speak("Error with speech recognition service")  # Provide audio feedback for errors
        except KeyboardInterrupt:
            print("Exiting...")
            break  # Exit the loop gracefully

# Clean up
board.exit()