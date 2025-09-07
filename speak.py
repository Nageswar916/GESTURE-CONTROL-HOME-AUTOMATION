import speech_recognition as sr
from pyfirmata import Arduino, SERVO, util
from time import sleep
import pyttsx3  # Import the text-to-speech library

# Initialize the recognizer and text-to-speech engine
r = sr.Recognizer()
mic = sr.Microphone(device_index=1)
port = 'COM16'  # Change this to your Arduino port
pin = 7
board = Arduino(port)
board.digital[pin].mode = SERVO

# Initialize the text-to-speech engine
engine = pyttsx3.init()

def rotate(pin, angle):
    board.digital[pin].write(angle)
    sleep(0.015)

def speak(text):
    engine.say(text)  # Queue the text to be spoken
    engine.runAndWait()  # Wait until the speech is finished

with mic as source:
    r.adjust_for_ambient_noise(source)
    print("Listening...")

    while True:
        try:
            audio = r.listen(source)
            command = r.recognize_google(audio).lower()  # Convert to lowercase for comparison
            print("You said:", command)  # Print the recognized command

            if command == 'rotate positive':
                print("rotate 180 degree")
                speak("rotate 180 degree")  # Provide audio feedback
                for i in range(0, 180):
                    rotate(pin, i)
            elif command == 'rotate negative':
                print("rotate 90 degree")
                speak("rotate 90 degree")  # Provide audio feedback
                for i in range(0, 90):
                    rotate(pin, i)

            elif command == 'led is on':
                print("LED is on")
                speak("LED is on")  # Provide audio feedback
                # Here you can add code to turn on the LED
                # Assuming you have an LED connected to a different pin, e.g., pin 11
                led_pin = 9  # Change this to your LED pin
                board.digital[led_pin].write(1)  # Turn on the LED
            elif command == 'led is 0f':
                print("LED is of")
                speak("LED is of")  # Provide audio feedback
                # Here you can add code to turn on the LED
                # Assuming you have an LED connected to a different pin, e.g., pin 11
                led_pin = 9  # Change this to your LED pin
                board.digital[led_pin].write(0)  # Turn on the LED

            else:
                print("Unrecognized command")
                speak("Unrecognized command")  # Provide audio feedback for unrecognized commands

        except sr.UnknownValueError:
            print("No audio understood")
            speak("No audio understood")  # Provide audio feedback for no audio
        except sr.RequestError as e:
            print(f"Could not request results from Google Speech Recognition service; {e}")
            speak("Error with speech recognition service")  # Provide audio feedback for errors
        except KeyboardInterrupt:
            print("Exiting...")
            break  # Exit the loop gracefully