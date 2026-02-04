import cv2

#fps------>frames per second. a camera must capture
#    multiple imgs again and again so we use looping statements

cam=cv2.VideoCapture(0)
#here 0 means accessing the system camera,to access external cam use 1 ,
#            use 2 if u want to access second cam when 2 cams are conmected

while True:
    ret,frame=cam.read()
    #ret is used to return value to frame variable
    cv2.line(frame,(400,50),(600,50),(180,70,70),5)
    cv2.circle(frame,(500,150),80,(255,180,180),5)
    cv2.rectangle(frame,(350,240),(550,290),(190,190,255),5)#rect
    cv2.rectangle(frame,(450,300),(550,400),(170,255,170),5)#square
    cv2.putText(frame,"MohanaAlamuri",(160,220),3,1,(205,80,90))
    cv2.imshow('Camera',frame)
    if cv2.waitKey(1) & 0xFF==ord('a'):
        break
cam.release()
cv2.destroyAllWindows()

#now cam is open,so record the video for 20 to 30 sec with(line,sq,rect,cir,textetc)
#use an already available video and all these operations
#save video in black and white(grey scale)
#   waitkey hold window, if we use 0 then user must close so a video will not
#      be shown, it will stop in the first frame itself,
#       until we close it 2nd frame wont be dislplayed. so we put '1',
#         thus open and close happens in 1 millisec
