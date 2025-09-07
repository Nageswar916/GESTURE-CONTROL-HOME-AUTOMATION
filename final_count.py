import numpy as np
import cv2

# Initialize kernel for morphological operations
kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))

# Open the video file
cap = cv2.VideoCapture("peoplecount1.mp4")

# Check if the video opened successfully
if not cap.isOpened():
    print("Error: Could not open video.")
    exit()

# Initialize counters
cin = 0
cout = 0
pre = 0
prei = 800

# Define the codec and create VideoWriter object
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter('Video_output.mp4', fourcc, 2, (680, 720), 1)

# Video processing loop
while True:
    ret, img = cap.read()
    if ret:
        # Crop the image
        img = img[80:, 100:]
        height, width, channels = img.shape
        
        # Apply median blur
        img = cv2.medianBlur(img, 5)

        # Morphological operations
        dilation = cv2.dilate(img, kernel, iterations=4)
        img = cv2.erode(dilation, kernel, iterations=6)

        # Convert to HSV color space
        hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
        lower = np.array([0, 0, 27])
        upper = np.array([200, 220, 220])
        mask = cv2.inRange(hsv, lower, upper)

        # Function to check crossing in
        def iscrossin(prei, cur):
            return 1 if prei < width / 2 and cur > width / 2 else 0

        # Function to check crossing out
        def iscrossout(pre, cur):
            return 1 if prei > width / 2 and cur < width / 2 else 0

        # Find contours
        contours, hierarchy = cv2.findContours(mask.copy(), cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
        n = len(contours)
        cnt = 0
        m = 0
        
        # Draw a vertical line in the center
        img = cv2.line(img, (width // 2, 0), (width // 2, height), (0, 0, 255), 4)

        for i in range(n):
            area = cv2.contourArea(contours[i])
            if 10000 < area < 25000:
                m = area
                cnt = i

                M = cv2.moments(contours[cnt])
                if M['m00'] != 0:  # Avoid division by zero
                    cx = int(M['m10'] / M['m00'])
                    cy = int(M['m01'] / M['m00'])

                    x, y, w, h = cv2.boundingRect(contours[cnt])
                    cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)
                    cur = cx
                    
                    if iscrossin(prei, cur):
                        if abs(prei - cur) < 60:
                            cout += 1
                    elif iscrossout(pre, cur):
                        if abs(pre - cur) < 60:
                            cin += 1
                    
                    pre = cur
                    prei = cur

        # Display the counts on the image
        IN = "IN: " + str(cin)
        OUT = "OUT: " + str(cout)
        cv2.putText(img, IN, (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
        cv2.putText(img, OUT, (10, 100), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

        # Show the processed image
        cv2.imshow('image', img)
        out.write(img)

        # Exit condition
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    else:
        break

# Release resources
cap.release()
out.release()
cv2.destroyAllWindows()