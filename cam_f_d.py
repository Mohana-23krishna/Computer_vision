import cv2

face_cascade = cv2.CascadeClassifier(r"data/haarcascade_frontalface_default.xml")# Load Haar Cascade

cam = cv2.VideoCapture(0)# Open webcam (0 = default camera)

while True:
    ret, frame = cam.read()
    if not ret:
        print("Failed to grab frame")
        break
    
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)# Convert to grayscale (Haar works only on gray)
    # Detect faces
    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(30, 30)
    )

    # Draw circle around each detected face
    for (x, y, w, h) in faces:
        center = (x + w//2, y + h//2)
        radius = w // 2
        cv2.circle(frame, center, radius, (0, 255, 0), 2)

    # Show output
    cv2.imshow("Webcam Face Detection", frame)

    # Press 'q' to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
# Release camera and close windows
cam.release()
cv2.destroyAllWindows()
