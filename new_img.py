import cv2

img = cv2.imread("img/flower.jpg", 0)

if img is None:
    print("Image not found!")
else:
    cv2.imshow("window_name", img)
    cv2.waitKey(0)
    #cv2.destroyAllWindows()
