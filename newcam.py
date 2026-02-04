import cv2
#Open camera
cam = cv2.VideoCapture(0)
#Get frame width and height
frame_width = int(cam.get(3))
frame_height = int(cam.get(4))

#Define the codec and create VideoWriter object
#Getting an mp4 video
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter('output.mp4', fourcc, 20.0, (frame_width, frame_height))

while True:
    ret, frame = cam.read()
    if not ret:
        break
    cv2.line(frame,(400,50),(600,50),(180,70,70),5)
    cv2.circle(frame,(500,150),80,(255,180,180),5)
    cv2.rectangle(frame,(350,240),(550,290),(190,190,255),5)#rect
    cv2.rectangle(frame,(450,300),(550,400),(170,255,170),5)#square
    cv2.putText(frame,"MohanaAlamuri",(160,220),3,1,(205,80,90))
    #Write frame to video file
    out.write(frame)

    #Show camera
    cv2.imshow('Camera', frame)

    # Press q to stop recording
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release everything
cam.release()
out.release()   
cv2.destroyAllWindows()
