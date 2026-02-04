import cv2
img = cv2.imread("img\flower.jpg",0)
#imread will take two parameters
#1st parametr is image path,
#2nd parameter is flag it has values of 0,1,-1
print(img)
#display the image
cv2.imshow('window_name', img)
#2 parameters as input
#1st parameter is window name
#2nd parameter is variable
cv2.waitKey(0)


#-215assertion error means image file didn't read properly
#unicode error place r before the address outside the quotation
