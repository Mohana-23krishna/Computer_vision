import cv2
img=cv2.imread("img\dulquer.jpg")
cv2.imshow('Dulqure_Salman',img)
cv2.imwrite('img\new_dulqure.jpg',img)
#imwrite is used to save the img in new file called new_dulqure [in this case]



cv2.waitKey(0)
cv2.destroyAllWindows()

