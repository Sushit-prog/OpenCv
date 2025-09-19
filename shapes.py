import cv2 as cv
import numpy as np
# Blank image you can draw on
blank = np.zeros((500,500,3), dtype='uint8')
cv.imshow('Blank',blank)
# img = cv.imread('inusoke.jpeg')
# cv.imshow('inusoke',img)

#1. Paint the image a certain color
blank[200:300, 300:400] = 0,0,255
cv.imshow('Red', blank)

#draw a rectangle
cv.rectangle(blank, (0,0), (250,250), (0,250,0), thickness=2)
cv.imshow('Rectangle', blank)
cv.waitKey(0)