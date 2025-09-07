import cv2
import mediapipe as mp
import pyautogui
import serial
import time

# Initialize serial communication with Arduino
arduino = serial.Serial('COM18', 9600)  # Change 'COM18' to your Arduino port
time.sleep(2)  # Wait for the connection to establish

# Initialize webcam and MediaPipe Face Mesh
cam = cv2.VideoCapture(0)
cam.set(cv2.CAP_PROP_FRAME_WIDTH, 1920)
cam.set(cv2.CAP_PROP_FRAME_HEIGHT, 1080)

face_mesh = mp.solutions.face_mesh.FaceMesh(refine_landmarks=True)
screen_w, screen_h = pyautogui.size()

frame_count = 0

# Define the positions for the buttons
buttons = {
    'ON1': (700, 300, 150, 70),  # Button for LED 1
    'ON2': (900, 300, 150, 70),  # Button for LED 2
    '0FF3': (700, 400, 150, 70),  # Button for LED 3
    '0FF1': (900, 400, 150, 70),  # Button for LED 4
    '0N3': (800, 500, 150, 70)   # Button for LED 5
}

# Set a distance threshold (you can adjust this value)
distance_threshold = 280  # Adjust this value based on your needs

while True:
    _, frame = cam.read()
    frame_count += 1
    if frame_count % 2 == 0:  # Process every second frame
        frame = cv2.flip(frame, 1)
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        output = face_mesh.process(rgb_frame)
        landmark_points = output.multi_face_landmarks

        if landmark_points:
            landmarks = landmark_points[0].landmark
            frame_h, frame_w, _ = frame.shape
            
            # Calculate the width of the face using landmarks
            face_width = abs(landmarks[234].x - landmarks[454].x) * frame_w  # Width between left and right cheek
            face_height = abs(landmarks[10].y - landmarks[152].y) * frame_h  # Height between chin and forehead
            face_size = (face_width + face_height) / 2  # Average size

            # Debugging output for face size
            print(f"Face Size: {face_size}")

            # Check if the face is too close
            if face_size < distance_threshold:
                cv2.putText(frame, "MOVE FORWARD TO ACTIVATE LIGHT", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
            else:
                # Track eye position
                for id, landmark in enumerate(landmarks[474:478]):
                    x = int(landmark.x * frame_w)
                    y = int(landmark.y * frame_h)
                    cv2.circle(frame, (x, y), 3, (0, 255, 0))

                    if id == 1:  # Right eye
                        screen_x = screen_w * landmark.x
                        screen_y = screen_h * landmark.y
                        pyautogui.moveTo(screen_x, screen_y)

                        # Debugging output
                        print(f"Cursor Position: ({screen_x}, {screen_y})")

                        # Check if the cursor is over any button
                        for led, (bx, by, bw, bh) in buttons.items():
                            if (bx < screen_x < bx + bw and by < screen_y < by + bh):
                                arduino.write(led.encode())  # Send LED command
                                print(f"{led} ON")
                                break  # Exit the loop after sending the command

            # Blink detection for mouse click (optional)
            left_eye_top = landmarks[145]
            left_eye_bottom = landmarks[159]
            if (left_eye_top.y - left_eye_bottom.y) < 0.004:  # Adjust threshold as needed
                pyautogui.click()
                pyautogui.sleep(1)

                # Draw the buttons on the frame
        for led, (bx, by, bw, bh) in buttons.items():
            color = (0, 255, 0) if '1' in led else (0, 0, 255)  # Green for LED1, Red for others
            cv2.rectangle(frame, (bx, by), (bx + bw, by + bh), color, 2)
            cv2.putText(frame, led, (bx + 30, by + 45), 
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

        cv2.imshow('Eye Controlled LED', frame)
        if cv2.waitKey(1) & 0xFF == 27:  # Press 'Esc' to exit
            break

cam.release()
cv2.destroyAllWindows()