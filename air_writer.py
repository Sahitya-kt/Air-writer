import cv2
import numpy as np

# 1. Camera Setup
cap = cv2.VideoCapture(1) # Agar error aaye toh 0 karein
cap.set(3, 1280) # Screen Width
cap.set(4, 720)  # Screen Height

cv2.namedWindow("Smooth Air Writer", cv2.WINDOW_NORMAL) 

# 2. Colors & Points Setup
# BGR format: [Blue, Green, Red]
colors = [(255, 0, 255), (0, 255, 0), (0, 0, 255), (0, 255, 255)]
colorIndex = 0 # Default Pink

# Drawing points storage
# [ [points of color 0], [points of color 1], ... ]
all_points = [[] for _ in range(len(colors))]

# 3. Detection Range (Aapka Blue Pen)
lower_blue = np.array([90, 60, 60])
upper_blue = np.array([130, 255, 255])

print("AI Writer Pro Shuru Ho Raha Hai...")

while True:
    success, frame = cap.read()
    if not success: break
    
    frame = cv2.flip(frame, 1)
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # --- UI DESIGN (Buttons on Screen) ---
    # Draw header buttons
    cv2.rectangle(frame, (40, 10), (140, 65), (122, 122, 122), -1)
    cv2.rectangle(frame, (160, 10), (255, 65), colors[0], -1)
    cv2.rectangle(frame, (275, 10), (370, 65), colors[1], -1)
    cv2.rectangle(frame, (390, 10), (485, 65), colors[2], -1)
    cv2.rectangle(frame, (505, 10), (600, 65), colors[3], -1)
    
    cv2.putText(frame, "CLEAR", (49, 45), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
    cv2.putText(frame, "PINK", (185, 45), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
    cv2.putText(frame, "GREEN", (298, 45), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
    cv2.putText(frame, "RED", (420, 45), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
    cv2.putText(frame, "YELLOW", (520, 45), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)

    # 4. Color Detection & Smooth Tracking
    mask = cv2.inRange(hsv, lower_blue, upper_blue)
    mask = cv2.medianBlur(mask, 5) # Smoothing noise
    
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    center = None

    if len(contours) > 0:
        c = max(contours, key=cv2.contourArea)
        if cv2.contourArea(c) > 500:
            ((x, y), radius) = cv2.minEnclosingCircle(c)
            center = (int(x), int(y))
            
            # --- Button Interaction Logic ---
            if center[1] <= 65:
                if 40 <= center[0] <= 140: # Clear Button
                    all_points = [[] for _ in range(len(colors))]
                elif 160 <= center[0] <= 255: colorIndex = 0 # Pink
                elif 275 <= center[0] <= 370: colorIndex = 1 # Green
                elif 390 <= center[0] <= 485: colorIndex = 2 # Red
                elif 505 <= center[0] <= 600: colorIndex = 3 # Yellow
            else:
                all_points[colorIndex].append(center)
            
            # Draw tracking circle
            cv2.circle(frame, center, int(radius), (0, 255, 255), 2)

    # 5. Drawing the Lines (Smoothly)
    for i in range(len(all_points)):
        for j in range(1, len(all_points[i])):
            if all_points[i][j-1] is not None and all_points[i][j] is not None:
                cv2.line(frame, all_points[i][j-1], all_points[i][j], colors[i], 5)

    # UI Design Enhancements
    cv2.putText(frame, "Sahitya's Air Writer Pro", (1000, 50), cv2.FONT_HERSHEY_TRIPLEX, 0.7, (255, 255, 255), 1)

    cv2.imshow("Smooth Air Writer", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
