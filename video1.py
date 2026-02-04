import cv2

#fps------>frames per second. a camera must capture
#    multiple imgs again and again so we use looping statements

cam=cv2.VideoCapture(0)
#here 0 means accessing the system camera,to access external cam use 1 ,
#            use 2 if u want to access second cam when 2 cams are conmected

while True:
    ret,frame=cam.read()
    cv2.imshow('Camera',frame)
    if cv2.waitKey(1) & 0xFF==ord('q'):
        break
cam.release()
cv2.destroyAllWindows()
