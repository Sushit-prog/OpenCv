import cv2 as cv

img = cv.imread('inusoke.jpeg')
cv.imshow('inosuke',img)
#converting and image to grayscale
gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
cv.imshow('Gray',gray)

#Blur an image
blur = cv.GaussianBlur(img, (7,7), cv.BORDER_DEFAULT)
cv.imshow('Blur',blur)

#Edge cascade
canny = cv.Canny(img, 125, 175)
cv.imshow('Canny Edges', canny)

#Dilating the image 
dilated = cv.dilate(canny, (3,3), iterations=2)#iteration makes the image canny thicker
cv.imshow('Dilated',dilated)

#Eroding
eroded = cv.erode(dilated, (3,3), iterations=2)
cv.imshow('Eroded',eroded)

#resize
resized = cv.resize(img, (500,500), interpolation=cv.INTER_AREA)
cv.imshow('Resized',resized)

#Croping
cropped = img[50:200, 200:400]
cv.imshow('Cropped',cropped)

cv.waitKey(0)