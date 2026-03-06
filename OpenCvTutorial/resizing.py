# resizing
import os
import cv2

img = cv2.imread(os.path.join('.','OpenCvTutorial', 'data','bird.jpg'))
n_img = cv2.resize(img,(1224,816))
print(n_img.shape)

cv2.imshow('new img',n_img)
cv2.waitKey(0)