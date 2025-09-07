import cv2
import mediapipe as mp
import pyautogui
import serial
import time

# Initialize serial communication with Arduino
arduino = serial.Serial('COM17', 9600)  # Change 'COM17' to your Arduino port
time.sleep(2)  # Wait for the connection to establish

# Initialize webcam and MediaPipe Face Mesh
cam = cv2.VideoCapture(0)
cam.set(cv2.CAP_PROP_FRAME_WIDTH, 1920)
cam.set(cv2.CAP_PROP_FRAME_HEIGHT, 1080)

face_mesh = mp.solutions.face_mesh.FaceMesh(refine_landmarks=True)
screen_w, screen_h = pyautogui.size()

frame_count = 0

# Define the positions for the buttons (x, y, width, height)
buttons = {
    'ON': (700, 300, 150, 70),
    'OFF': (900, 300, 150, 70),
    'LED1': (700, 400, 150, 70),
    'LED2': (900, 400, 150, 70),
    'LED3': (700, 500, 150, 70),
    'LED4': (900, 500, 150, 70),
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
                        for button_name, button_pos in buttons.items():
                            if (button_pos[0] < screen_x < button_pos[0] + button_pos[2] and
                                button_pos[1] < screen_y < button_pos[1] + button_pos[3]):
                                if button_name == 'ON':
                                    arduino.write(b'1')  # Turn LED on
                                    print("LED ON")
                                elif button_name == 'OFF':
                                    arduino.write(b'0')  # Turn LED off
                                    print("LED OFF")
                                elif button_name == 'LED1':
                                    arduino.write(b'2')  # Control LED1
                                    print("LED 1 ON")
                                elif button_name == 'LED2':
                                    arduino.write(b'3')  # Control LED2
                                    print("LED 2 ON")
                                elif button_name == 'LED3':
                                    arduino.write(b'4')  # Control LED3
                                    print("LED 3 ON")
                                elif button_name == 'LED4':
                                    arduino.write(b'5')  # Control LED4
                                    print("LED 4 ON")

            # Blink detection for mouse click (optional)
            left_eye_top = landmarks[145]
            left_eye_bottom = landmarks[159]
            if (left_eye_top.y - left_eye_bottom.y) < 0.004:  # Adjust threshold as needed
                pyautogui.click()
                pyautogui.sleep(1)

        # Draw the buttons on the frame
        for button_name, button_pos in buttons.items():
            color = (0, 255, 0) if button_name in ['ON', 'LED1', 'LED2', 'LED3', 'LED4'] else (0, 0, 255)
            cv2.rectangle(frame, (button_pos[0], button_pos[1]), 
                          (button_pos[0] + button_pos[2], button_pos[1] + button_pos[3]), color, 2)
            cv2.putText(frame, button_name, (button_pos[0] + 50, button_pos[1] + 50), 
                        cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)

        cv2.imshow('Eye Controlled LED', frame)
        if cv2.waitKey(1) & 0xFF == 27:  # Press 'Esc' to exit
            break

cam.release()
cv2.destroyAllWindows()