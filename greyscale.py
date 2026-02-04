import cv2
input_video = r"C:\Users\91994\Desktop\Computer_Vision_Work\img\video2.mp4"
output_video = "grayscale_output.avi"

cap = cv2.VideoCapture(input_video)

if not cap.isOpened():
    print("❌ Error: Cannot open video")
    exit()

# Get video properties
frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = cap.get(cv2.CAP_PROP_FPS)

#Fix if FPS = 0
if fps == 0 or fps is None:
    fps = 25

print("Width:", frame_width, "Height:", frame_height, "FPS:", fps)

# Use safe codec
fourcc = cv2.VideoWriter_fourcc(*'MJPG')

#Important: grayscale = False because VideoWriter expects 3-channel
out = cv2.VideoWriter(output_video, fourcc, fps, (frame_width, frame_height), isColor=True)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    #Convert to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    #Convert back to BGR so VideoWriter can save it
    gray_bgr = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)

    # Write frame
    out.write(gray_bgr)

    cv2.imshow("Grayscale Video", gray)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
out.release()
cv2.destroyAllWindows()
print("✅ Done! Saved as", output_video)
