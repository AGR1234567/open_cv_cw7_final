import cv2
import os
import numpy as np

vid=cv2.VideoCapture('C:/Users/shuvo/OneDrive/Documents/Aurin - Home/Python classes/practice/Open CV/videos/video.mp4')

bg=None
for i in range(60):
    bool,img=vid.read()
    bg=img
bg=np.flip(bg,axis=1)
while vid.isOpened():
    bool,img=vid.read()
    img=np.flip(img,axis=1)         #flip img
    hsv_img=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
    lower_red=np.array([0,120,40])
    upper_red=np.array([100,255,255])
    mask1=cv2.inRange(hsv_img,lower_red,upper_red)
    lower_red=np.array([170,40,40])
    upper_red=np.array([180,255,255])
    mask2=cv2.inRange(hsv_img,lower_red,upper_red)
    mask1=mask1+mask2
    mask1=cv2.morphologyEx(mask1,cv2.MORPH_OPEN,np.ones((3,3),np.uint8),iterations=1)
    mask2=cv2.bitwise_not(mask1)
    result1=cv2.bitwise_and(bg,bg,mask=mask1)
    result2=cv2.bitwise_and(img,img,mask=mask2)
    finalresult=cv2.addWeighted(result1,1,result2,1,0)
    cv2.imshow('Video',finalresult)
    key=cv2.waitKey(10)
    if key==27:
        break