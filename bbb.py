import speech_recognition as sr
from pyfirmata import Arduino, SERVO, util
from time import sleep
import pyttsx3  # Import the text-to-speech library

# Initialize the recognizer and text-to-speech engine
r = sr.Recognizer()
mic = sr.Microphone(device_index=1)  # Change this to your microphone index
port = 'COM16'  # Change this to your Arduino port
servo_pin = 7  # Pin for the servo motor
led1_pin = 9   # Pin for the first LED (Study Lamp)
led2_pin = 10  # Pin for the second LED (Kitchen Bulb)
led3_pin = 11  # Pin for the third LED (Bedroom Light)
led4_pin = 12  # Pin for the fourth LED (Front Gate Light)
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
for led_pin in [led1_pin, led2_pin, led3_pin, led4_pin, led5_pin]:
    board.digital[led_pin].mode = 1  # Set LED pin mode to OUTPUT

with mic as source:
    r.adjust_for_ambient_noise(source, duration=0.2)  # Shorter duration for ambient noise adjustment
    print("Listening...")

    while True:
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=3)  # Shorter timeout and phrase time limit
            command = r.recognize_google(audio).lower()  # Convert to lowercase for comparison
            print("You said:", command)  # Print the recognized command

            if command == 'rotate 180 degree':
                print("Rotating to 180 degrees")
                speak("Rotating to 180 degrees")  # Provide audio feedback
                for i in range(0, 181):  # Rotate from 0 to 180 degrees
                    rotate(servo_pin, i)

            elif command == 'rotate 90 degree':
                print("Rotating to 90 degrees")
                speak("Rotating to 90 degrees")  # Provide audio feedback
                for i in range(0, 91):  # Rotate from 0 to 90 degrees
                    rotate(servo_pin, i)

            elif command == 'one':
                print("Study lamp is on")
                speak("Study lamp is on")  # Provide audio feedback
                board.digital[led1_pin].write(1)  # Turn on LED one

            elif command == 'two':  # Corrected from 'study lamp of'
                print("Study lamp is off")
                speak("Study lamp is off")  # Provide audio feedback
                board.digital[led1_pin].write(0)  # Turn off LED one

            elif command == 'kitchen bulb on':
                print("Kitchen bulb is on")
                speak("Kitchen bulb is on")  # Provide audio feedback
                board.digital[led2_pin].write(1)  # Turn on LED two

            elif command == 'kitchen bulb off':
                print("Kitchen bulb is off")
                speak("Kitchen bulb is off")  # Provide audio feedback
                board.digital[led2_pin].write(0)  # Turn off LED two

            elif command == 'bedroom light on':
                print("Bedroom light is on")
                speak("Bedroom light is on")  # Provide audio feedback
                board.digital[led3_pin].write(1)  # Turn on LED three

            elif command == 'bedroom light off':
                print("Bedroom light is off")
                speak("Bedroom light is off")  # Provide audio feedback
                board.digital[led3_pin].write(0)  # Turn off LED three

            elif command == 'front gate light on':
                print("Front gate light is on")
                speak("Front gate light is on")  # Provide audio feedback
                board.digital[led4_pin].write(1)  # Turn on LED four

            elif command == 'front gate light off':
                print("Front gate light is off")
                speak("Front gate light is off")  # Provide audio feedback
                board.digital[led4_pin].write(0)  # Turn off LED four

            elif command == 'socket on':
                print("Socket is on")
                speak("Socket is on")  # Provide audio feedback
                board.digital[led5_pin].write(1)  # Turn on LED five

            elif command == 'socket of':
                print("Socket is off")
                speak("Socket is off")  # Provide audio feedback
                board.digital[led5_pin].write(0)  # Turn off LED five

            else:
                print("Command not recognized")
                speak("Command not recognized")  # Provide audio feedback for unrecognized commands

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