import cv2
img=cv2.imread("img\Mahesh_Babu_in_Spyder.jpg",0)
print(img)
cv2.imshow('MaheshBabu',img)
cv2.waitKey(200)
