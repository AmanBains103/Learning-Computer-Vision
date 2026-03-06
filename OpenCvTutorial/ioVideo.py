import os
import cv2

# read video
video_path = os.path.join('.','OpenCvTutorial', 'data', 'samplevid.mp4')
video = cv2.VideoCapture(video_path)
# visualize video
ret = True
while ret:
    ret, frame = video.read()

    cv2.imshow('frame',frame)
    cv2.waitKey(1)

video.release()
cv2.destroyAllWindows()