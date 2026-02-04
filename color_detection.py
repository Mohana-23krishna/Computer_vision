import cv2
import numpy as np
cam = cv2.VideoCapture(0, cv2.CAP_DSHOW)#0 indecates default system cam
while True:
    ret,frame=cam.read()
    hsv=cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    #h- 0 to 180
    #s- 0 to 255
    #value - 0 to 255
    lower_blue=np.array([0,120,70])
    upper_blue=np.array([10,255,255])
    mask=cv2.inRange(hsv,lower_blue,upper_blue)
    result=cv2.bitwise_and(frame,frame,mask=mask)
    cv2.imshow('Window',result)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cam.release()
cv2.destroyAllWindows()
#use hsv color picker from google and get color codes
    
