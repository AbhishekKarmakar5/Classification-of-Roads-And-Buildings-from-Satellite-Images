# ORB (Oriented FAST and Rotated BRIEF) Algorithm

# Import Necessary library
import cv2
import numpy as np

# Load input image and convert to grayscale
image = cv2.imread('scr.png')
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Create ORB , we can specify the number of key points we desire. Here we set to 1000.
orb = cv2.ORB_create(1000, 1.2)

# Obtain descriptors and new final keypoints using ORB
keypoints, descriptors = orb.detectAndCompute(gray, None)
print("Number of keypoints Detected: ", len(keypoints))

# Draw rich key points on input image
image = cv2.drawKeypoints( image, keypoints, None, flags= cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)

# Store Image
#cv2.imwrite("ORB.jpg", image)

cv2.imshow("ORB", image)
cv2.waitKey()
cv2.destroyAllWindows()