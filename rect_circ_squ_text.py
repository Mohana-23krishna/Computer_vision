import cv2
img=cv2.imread("img\dulquer.jpg",0)

cv2.rectangle(img,(300,250),(50,90),(20,20,0),5)

#used to draw line, we should give 6 parameters[img,startpoin,endpoint,color,thickness,linetype]
#we must follow this order

cv2.rectangle(img,(100,100),(300,300),(255,255,255),5)#square[(x2-x1)=(y2-y1)]
#square_syntax----->v2.rectangle(img,(x1,y1),(x2,y2),(255,255,255),5)

cv2.circle(img,(5,50),80,(20,200,0),5)
#parameters[img,centre,radius,color,thickness,linetype]

cv2.putText(img,"DulqureSalman",(120,220),3,1,(255,255,255))

#syntax------>cv2.putText(img, text, position, font, size, color)


cv2.imshow('window2',img)
cv2.imwrite('img\new_dulqure.jpg',img)
#imwrite is used to save the img in new file called new_dulqure [in this case]





cv2.waitKey(0)
cv2.destroyAllWindows()
#cv2.rectangle()
#cv2.circle()
#cv2.puttext()
