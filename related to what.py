import cv2
import mediapipe as mp
import time
import what as cnt
import speech_recognition as sr
import threading

time.sleep(2.0)

mp_draw = mp.solutions.drawing_utils
mp_hand = mp.solutions.hands

tipIds = [4, 8, 12, 16, 20]

video = cv2.VideoCapture(0)

# Initialize the speech recognizer
recognizer = sr.Recognizer()
voice_control_active = False

def listen_for_commands():
    global voice_control_active
    with sr.Microphone() as source:
        while True:
            if voice_control_active:
                print("Listening for commands...")
                audio = recognizer.listen(source)
                try:
                    command = recognizer.recognize_google(audio)
                    print(f"Command received: {command}")
                    if "turn on" in command:
                        cnt.led(1)  # Example: turn on LED
                    elif "turn off" in command:
                        cnt.led(0)  # Example: turn off LED
                    elif "set to" in command:
                        try:
                            number = int(command.split("set to")[-1].strip())
                            if 0 <= number <= 5:
                                cnt.led(number)  # Set LED to the specified number
                        except ValueError:
                            print("Invalid number")
                except sr.UnknownValueError:
                    print("Could not understand audio")
                except sr.RequestError as e:
                    print(f"Could not request results; {e}")

def toggle_voice_control():
    global voice_control_active
    while True:
        user_input = input("Press 's' to activate voice control, 'g' to activate gesture control: ")
        if user_input.lower() == 's':
            voice_control_active = True
            print("Voice control activated.")
        elif user_input.lower() == 'g':
            voice_control_active = False
            print("Gesture control activated.")

# Start the voice command listener in a separate thread
threading.Thread(target=listen_for_commands, daemon=True).start()

with mp_hand.Hands(min_detection_confidence=0.5,
                   min_tracking_confidence=0.5) as hands:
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

        if not voice_control_active:  # Only process gestures if voice control is inactive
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
                cnt.led(total)

                # Display the count on the screen
                cv2.rectangle(image, (20, 300), (270, 425), (0, 255, 0), cv2.FILLED)
                cv2.putText(image, str(total), (45, 375), cv2.FONT_HERSHEY_SIMPLEX,
                            2, (255, 0, 0), 5)
                cv2.putText(image, "LED", (100, 375), cv2.FONT_HERSHEY_SIMPLEX,
                            2, (255, 0, 0), 5)

        cv2.imshow("Frame", image)
        k = cv2.waitKey(1)
        if k == ord('q'):
            break

# Release the video capture and destroy all OpenCV windows
video.release()
cv2.destroyAllWindows()