import cv2

cam = cv2.VideoCapture(0)

print("Opened:", cam.isOpened())

while True:
    ret, frame = cam.read()
    print("Frame:", ret)
    if ret:
        cv2.imshow("Test", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()
