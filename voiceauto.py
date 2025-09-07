import cv2
import mediapipe as mp
from pyfirmata import Arduino, SERVO, util
import time
import speech_recognition as sr
from time import sleep
import pyttsx3 

# Initialize speech recognition and text-to-speech
r = sr.Recognizer()
mic = sr.Microphone(device_index=1)  # Change this to your microphone index
port = 'COM16'  # Change this to your Arduino port
pin = 9  # Servo pin
led_pin = 10  # LED pin
board = Arduino(port)
board.digital[pin].mode = SERVO
board.digital[led_pin].mode = SERVO  # Assuming you want to control the LED with a digital pin

# Initialize the text-to-speech engine
engine = pyttsx3.init()

def rotate(pin, angle):
    board.digital[pin].write(angle)
    sleep(0.015)  # Delay for servo to reach the position

def speak(text):
    engine.say(text)  # Queue the text to be spoken
    engine.runAndWait()  # Wait until the speech is finished

# Speech recognition loop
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
                for i in range(0, 181, 5):  # Rotate in steps of 5 degrees
                    rotate(pin, i)

            elif command == 'led is on':
                print("LED is on")
                speak("LED is on")  # Provide audio feedback
                board.digital[led_pin].write(0)  # Turn on the LED

            elif command == 'led is off':
                print("LED is off")
                speak("LED is off")  # Provide audio feedback
                board.digital[led_pin].write(1)  # Turn off the LED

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

# Hand gesture recognition
mp_draw = mp.solutions.drawing_utils
mp_hand = mp.solutions.hands

tipIds = [4, 8, 12, 16, 20]
video = cv2.VideoCapture(0)

with mp_hand.Hands(min_detection_confidence=0.5, min_tracking_confidence=0.5) as hands:
    while True:
        ret, image = video.read()
        image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        image.flags.writeable = False
        results = hands.process(image)
        image.flags.writeable = True
        image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)
        lmList = []

        if results.multi_hand_landmarks:
            for hand_landmark in results.multi_hand_landmarks:
                myHands = results.multi_hand_landmarks[0]
                for id, lm in enumerate(myHands.landmark):
                    h, w, c = image.shape
                    cx, cy = int(lm.x * w), int(lm.y * h)
                    lmList.append([id, cx, cy])
                mp_draw.draw_landmarks(image, hand_landmark, mp_hand.HAND_CONNECTIONS)

        fingers = []
        if len(lmList) != 0:
            if lmList[tipIds[0]][1] > lmList[tipIds[0] - 1][1]:
                fingers.append(1)
            else:
                fingers.append(0)
            for id in range(1, 5):
                if lmList[tipIds[id]][2] < lmList[tipIds[id] - 2][2]:
                    fingers.append(1)
                else:
                    fingers.append(0)

                total = fingers.count(1)

            # Display the number of fingers detected
            cv2.rectangle(image, (20, 300), (270, 425), (0, 255, 0), cv2.FILLED)
            cv2.putText(image, str(total), (45, 375), cv2.FONT_HERSHEY_SIMPLEX,
                        2, (255, 0, 0), 5)
            cv2.putText(image, "LED", (100, 375), cv2.FONT_HERSHEY_SIMPLEX,
                        2, (255, 0, 0), 5)

            # Control LED based on the number of fingers
            if total > 0:
                board.digital[led_pin].write(1)  # Turn on the LED if fingers are detected
            else:
                board.digital[led_pin].write(0)  # Turn off the LED if no fingers are detected

        # Show the image with the hand landmarks and finger count
        cv2.imshow("Frame", image)
        k = cv2.waitKey(1)
        if k == ord('q'):
            break  # Exit the loop if 'q' is pressed

# Release resources
video.release()
cv2.destroyAllWindows()