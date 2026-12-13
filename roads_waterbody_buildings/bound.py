import cv2
import numpy as np

#https://www2.seas.gwu.edu/~ayoussef/papers/ImageDownUpSampling-CISST99.pdf

img = cv2.pyrDown(cv2.imread("screen.png", cv2.IMREAD_UNCHANGED))
#img = cv2.pyrUp(cv2.imread("screen.png", cv2.IMREAD_UNCHANGED))

ret, thresh = cv2.threshold(cv2.cvtColor(img.copy(), cv2.COLOR_BGR2GRAY) , 127, 255, cv2.THRESH_TOZERO)
contours, hier = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

for c in contours:
	# find bounding box coordinates
	x,y,w,h = cv2.boundingRect(c)
	cv2.rectangle(img, (x,y), (x+w, y+h), (0, 255, 0), 2) #green

	# find minimum area
	rect = cv2.minAreaRect(c)
	#The function calculates and returns the minimum-area bounding rectangle (possibly rotated) for a specified point set.
	
	# calculate coordinates of the minimum area rectangle
	box = cv2.boxPoints(rect)
	# normalize coordinates to integers
	box = np.int0(box)

	# draw contours
	#cv2.drawContours(img, [box], 0, (0,0, 255), 3) #red

cv2.drawContours(img, contours, -1, (255, 0, 0), 1) #blue
cv2.imshow("Concrete Terris", img)
cv2.waitKey()
cv2.destroyAllWindows()