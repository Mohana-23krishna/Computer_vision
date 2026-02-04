import cv2
import numpy as np

cam = cv2.VideoCapture(0)

while True:
    ret, frame = cam.read()
    if not ret:
        break

    h, w, _ = frame.shape
    cx, cy = w // 2, h // 2

    x1, y1 = max(cx-100, 0), max(cy-100, 0)
    x2, y2 = min(cx+100, w), min(cy+100, h)

    roi = frame[y1:y2, x1:x2]
    hsv = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV)

    colors = {
        "Red":   [(0,120,70), (10,255,255)],
        "Blue":  [(100,150,0), (140,255,255)],
        "Green": [(40,70,70), (80,255,255)],
        "Yellow":[(20,100,100), (35,255,255)]
    }

    detected_color = "Unknown"
    max_pixels = 0

    for color, (lower, upper) in colors.items():
        mask = cv2.inRange(hsv, np.array(lower), np.array(upper))
        count = cv2.countNonZero(mask)

        if count > max_pixels:
            max_pixels = count
            detected_color = color

    cv2.rectangle(frame, (x1,y1), (x2,y2), (255,255,255), 2)
    cv2.putText(frame, f"Color: {detected_color}", (30,40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

    cv2.imshow("Color Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()
