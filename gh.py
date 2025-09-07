import cv2
import pyfirmata
from cvzone.HandTrackingModule import HandDetector
import numpy as np

# Initialize the webcam
cap = cv2.VideoCapture(0)
# Set size of the screen
ws, hs = 1280, 720
cap.set(3, ws)
cap.set(4, hs)

# Check if the camera is opened
if not cap.isOpened():
    print("Camera couldn't Access")
    exit()

# Initialize the hand detector
detector = HandDetector(detectionCon=0.7)

# Connect to the Arduino board
port = "COM16"  # Change this to your Arduino's COM port
board = pyfirmata.Arduino(port)
servo_pinX = board.get_pin('d:9:s')  # Pin 9 for servo X
servo_pinY = board.get_pin('d:10:s') # Pin 10 for servo Y

# Main loop
while True:
    success, img = cap.read()
    img = cv2.flip(img, 1)  # Flip the image horizontally
    img = detector.findHands(img)  # Detect hands
    lmList, bboxInfo = detector.findPosition(img)  # Get hand landmarks

    if lmList:
        fx, fy = lmList[9][0], lmList[9][1]  # Get the position of the index finger
        posFinger = [fx, fy]

        # Convert coordinates to servo degrees
        servoX = np.interp(fx, [0, ws], [0, 180])
        servoY = np.interp(fy, [0, hs], [0, 180])

        # Draw visual feedback
        cv2.circle(img, (fx-20, fy+50), 15, (0, 0, 255), cv2.FILLED)  # Draw circle on fingertip
        cv2.putText(img, str(posFinger), (fx-10, fy+40), cv2.FONT_HERSHEY_PLAIN, 2, (0, 0, 255), 3)
        cv2.line(img, (0, fy+50), (ws, fy+50), (0, 0, 0), 2)  # Draw x line
        cv2.line(img, (fx-20, hs), (fx-20, 0), (0, 0, 0), 2)  # Draw y line
        cv2.putText(img, f'Servo X: {int(servoX)} deg', (50, 50), cv2.FONT_HERSHEY_PLAIN, 2, (255, 0, 0), 2)
        cv2.putText(img, f'Servo Y: {int(servoY)} deg', (50, 100), cv2.FONT_HERSHEY_PLAIN, 2, (255, 0, 0), 2)

        # Write the servo angles to the Arduino
        servo_pinX.write(servoX)
        servo_pinY.write(servoY)

    # Show the image
    cv2.imshow("Image", img)
    cv2.waitKey(1)  # Wait for 1 ms

# Release the camera and close all OpenCV windows
cap.release()
cv2.destroyAllWindows()
