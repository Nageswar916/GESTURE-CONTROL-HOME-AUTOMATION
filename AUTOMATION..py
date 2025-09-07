import speech_recognition as sr
from pyfirmata import Arduino, SERVO, util
from time import sleep

# Initialize the recognizer
r = sr.Recognizer()

# Use the correct class name for Microphone
mic = sr.Microphone(device_index=1)

# Set up the Arduino board (make sure to specify the correct port)
# board = Arduino('COM3')  # Replace 'COM3' with your Arduino port

with mic as source:
    r.adjust_for_ambient_noise(source)
    print("Listening...")

    while True:
        try:
            audio = r.listen(source)
            command = r.recognize_google(audio).lower()  # Convert to lowercase for comparison
            
            if command == 'switch on':
                print("Switch is on")
                # Here you can add code to control the Arduino, e.g., board.digital[pin].write(1)
            else:
                print("Received command:", command)

        except sr.UnknownValueError:
            print("No audio understood")
        except sr.RequestError as e:
            print(f"Could not request results from Google Speech Recognition service; {e}")
        except KeyboardInterrupt:
            print("Exiting...")
            break  # Exit the loop gracefully