import cv2
import os

print("Working directory:", os.getcwd())
# read image
image_path = os.path.join('.', 'OpenCvTutorial', 'data', 'bird.jpg')

img = cv2.imread(image_path)

# write image
cv2.imwrite(image_path,img)

# visulize image
cv2.imshow('image',img)
cv2.waitKey(0)  