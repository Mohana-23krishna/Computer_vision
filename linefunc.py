import cv2
img=cv2.imread("img\dulquer.jpg",0)

cv2.line(img,(50,70),(200,50),(20,200,0),5)
#used to draw line, we should give 6 parameters[img,startpoin,endpoint,color,thickness,linetype]
#we must follow this order
cv2.imshow('window2',img)
cv2.imwrite('img\new_dulqure.jpg',img)
#imwrite is used to save the img in new file called new_dulqure [in this case]



cv2.waitKey(0)
cv2.destroyAllWindows()
#cv2.rectangle()
#cv2.circle()
