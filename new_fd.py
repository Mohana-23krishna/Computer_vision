import cv2
face_cascade=cv2.CascadeClassifier(r"data\haarcascade_frontalface_default.xml")#got this file from google haarcascadefrontalface
cam=cv2.VideoCapture(0)
#here 0 means accessing the system camera,to access external cam use 1 ,
#            use 2 if u want to access second cam when 2 cams are conmected

while True:
    ret,frame=cam.read()
grey=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)#google these color codes mul opitions of color codes must occur
face=face_cascade.detectMultiScale(grey,scaleFactor=1.1,minNeighbors=5,minSize=(30,30))
#1st run- 80%scale down
#2nd run -60%scale down and it continues. so more the nummber better  is the model,
#based on no of votings by neighbor pixel,the conformation of presence of obj at that location

#to  get mul boxes for mul imgs , we need to write the loops

for(x,y,w,h)in face:
    cv2.rectangle(img,(x,y),(x+w,y+h),(180,140,140),2)
cv2.imshow("face",img)
cv2.waitKey(0)
cv2.destroyAllWindows()
