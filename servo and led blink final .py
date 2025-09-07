import speech_recognition as sr
from pyfirmata import Arduino, SERVO, util
from time import sleep
import pyttsx3  # Import the text-to-speech library
import cv2  # Import the OpenCV library
import mediapipe as mp  # Import the MediaPipe library for hand tracking
import threading

# Initialize the recognizer and text-to-speech engine
r = sr.Recognizer()
mic = sr.Microphone(device_index=1)  # Change this to your microphone index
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

# Initialize the MediaPipe hands class
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    model_complexity=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)
mp_drawing = mp.solutions.drawing_utils

# Initialize the video capture
cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)  # Set width to 1280 pixels
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)  # Set height to 720 pixels

with mic as source:
    r.adjust_for_ambient_noise(source)
    print("Listening...")

    while True:
        try:
            # Read a frame from the video capture
            ret, frame = cap.read()
            if not ret:
                print("Failed to grab frame")
                break

            # Convert the frame to RGB
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

            # Process the frame using MediaPipe hands
            results = hands.process(rgb_frame)

            # Draw the hand annotations on the frame
            if results.multi_hand_landmarks:
                for hand_landmarks in results.multi_hand_landmarks:
                    mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

                    # Get the number of fingers up
                    fingers = []
                    for id, lm in enumerate(hand_landmarks.landmark):
                        h, w, c = frame.shape
                        cx, cy = int(lm.x * w), int(lm.y * h)
                        if id == 4:  # Thumb
                            # Check if the thumb is significantly raised
                            thumb_base_y = hand_landmarks.landmark[3].y * h
                            if cy < thumb_base_y - 20:  # Adjust threshold as needed
                                fingers.append(1)
                            else:
                                fingers.append(0)
                        elif id == 8:  # Index finger
                            if cy < hand_landmarks.landmark[6].y * h:
                                fingers.append(1)
                            else:
                                fingers.append(0)
                        elif id == 12:  # Middle finger
                            if cy < hand_landmarks.landmark[10].y * h:
                                fingers.append(1)
                            else:
                                fingers.append(0)
                        elif id == 16:  # Ring finger
                            if cy < hand_landmarks.landmark[14].y * h:
                                fingers.append(1)
                            else:
                                fingers.append(0)
                        elif id == 20:  # Pinky
                            if cy < hand_landmarks.landmark[18].y * h:
                                fingers.append(1)
                            else:
                                fingers.append(0)

                    total_fingers = fingers.count(1)

                    # Debugging information
                    print(f"Detected fingers: {total_fingers}, Finger states: {fingers}")

                    # Perform actions based on the number of fingers up
                    if total_fingers == 1:
                        print("One finger up")
                        threading.Thread(target=speak, args=("One finger up",)).start()
                        rotate(pin, 90)  # Rotate to 90 degrees
                        led_pin1 = 9  # Change this to your LED pin
                        board.digital[led_pin1].write(1)  # Turn on the LED
                        sleep(0.15)
                        board.digital[led_pin1].write(0)  # Turn off the LED
                    elif total_fingers == 2:
                        print("Two fingers up")
                        threading.Thread(target=speak, args=("Two fingers up",)).start()
                        rotate(pin, 180)  # Rotate to 180 degrees
                        led_pin2 = 10  # Change this to your LED pin
                        board.digital[led_pin2].write(1)  # Turn on the LED
                        sleep(0.15)
                        board.digital[led_pin2].write(0)  # Turn off the LED
                    elif total_fingers == 3:
                        print("Three fingers up")
                        threading.Thread(target=speak, args=("Three fingers up",)).start()
                        led_pin3 = 11  # Change this to your LED pin
                        board.digital[led_pin3].write(1)  # Turn on the LED
                        sleep(0.15)
                        board.digital[led_pin3].write(0)  # Turn off the LED
                    elif total_fingers == 4:
                        print("four fingers up")
                        threading.Thread(target=speak, args=("four fingers up",)).start()
                        led_pin4 = 12  # Change this to your LED pin
                        board.digital[led_pin4].write(1)  # Turn on the LED
                        sleep(0.15)
                        board.digital[led_pin4].write(0)  # Turn off the LED
                    elif total_fingers == 5:
                        print("five fingers up")
                        threading.Thread(target=speak, args=("five fingers up",)).start()
                        led_pin5 = 13  # Change this to your LED pin
                        board.digital[led_pin5].write(1)  # Turn on the LED
                        sleep(0.15)
                        board.digital[led_pin5].write(0)  # Turn off the LED

            # Display the resulting frame
            cv2.imshow('Hand Tracking', frame)

            # Exit the loop if the 'q' key is pressed
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        except Exception as e:
            print(f"Error: {e}")

# Release the video capture and close any OpenCV windows
cap.release()
cv2.destroyAllWindows()