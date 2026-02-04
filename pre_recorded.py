import cv2
cap = cv2.VideoCapture(r"C:\Users\91994\Desktop\Computer_Vision_Work\img\video2.mp4")   #video filename here

# Get video properties
frame_width = int(cap.get(3))
frame_height = int(cap.get(4))
fps = cap.get(cv2.CAP_PROP_FPS)

#XVID CODEC
fourcc = cv2.VideoWriter_fourcc(*'XVID')
out = cv2.VideoWriter("output_annotated.avi", fourcc, fps, (frame_width, frame_height))


while True:
    ret, frame = cap.read()
    if not ret:
        break   # video finished
    cv2.line(frame, (400,50), (600,50), (180,70,70), 5)
    cv2.circle(frame, (500,150), 80, (255,180,180), 5)
    cv2.rectangle(frame, (350,240), (550,290), (190,190,255), 5)  # rectangle
    cv2.rectangle(frame, (450,300), (550,400), (170,255,170), 5)  # square
    cv2.putText(frame, "GODAVARI", (160,220), 3, 1, (205,80,90))
    out.write(frame)#saves video in mp4 that cant be done by imwrite()
    cv2.imshow("Annotated Video", frame)#showing preview

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cap.release()
out.release()
cv2.destroyAllWindows()
