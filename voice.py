import speech_recognition as sr
from pyfirmata import Arduino, SERVO, util
from time import sleep
import pyttsx3  # Import the text-to-speech library
import datetime  # For getting the current time

# Initialize the recognizer and text-to-speech engine
r = sr.Recognizer()
mic = sr.Microphone(device_index=1)
port = 'COM16'  # Change this to your Arduino port
pin = 10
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

def get_current_time():
    now = datetime.datetime.now()
    return now.strftime("%H:%M")

with mic as source:
    r.adjust_for_ambient_noise(source)
    print("Listening...")

    while True:
        try:
            audio = r.listen(source)
            command = r.recognize_google(audio).lower()  # Convert to lowercase for comparison
            print("You said:", command)  # Print the recognized command

            if command == 'switch on':
                print("Switch is on")
                speak("Switch is on")  # Provide audio feedback
                for i in range(0, 180):
                    rotate(pin, i)

            elif command == 'led is on':
                print("LED is on")
                speak("LED is on")  # Provide audio feedback
                led_pin = 11  # Change this to your LED pin
                board.digital[led_pin].write(1)  # Turn on the LED

            elif command == 'what time is it':
                current_time = get_current_time()
                print(f"The current time is {current_time}")
                speak(f"The current time is {current_time}")

            elif command == 'hello':
                print("Hello! How can I assist you today?")
                speak("Hello! How can I assist you today?")

            elif command == 'goodbye':
                print("Goodbye! Have a great day!")
                speak("Goodbye! Have a great day!")
                break  # Exit the loop gracefully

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