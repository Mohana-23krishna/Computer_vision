import cv2

# Read both images in COLOR mode
img1 = cv2.imread("img/sai_pallavi.jpg")
img2 = cv2.imread("img/Mahesh_Babu_in_Spyder.jpg")

# Check if images loaded
if img1 is None or img2 is None:
    print("Error loading images")
    exit()

# Resize both images to same size
img1 = cv2.resize(img1, (500, 500))
img2 = cv2.resize(img2, (500, 500))

# Join images horizontally
img = cv2.hconcat([img1, img2])

# Show result
cv2.imshow("Two Images in One Window", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
