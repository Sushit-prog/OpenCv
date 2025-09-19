import cv2 as cv

# img = cv.imread('inusoke.jpeg')#the method imread will read the image as pixels

# cv.imshow('inusoke',img)

#reading videos
capture = cv.VideoCapture('randomvideo.mp4')

while True:
  isTrue,frame = capture.read()#it will read the video frame by frame
  cv.imshow('Video',frame)

  if cv.waitKey(20) & 0xFF == ord('d'):#if d is pressed we will me taken out of the video
    break

capture.release()
cv.destroyAllWindows()

#cv.waitKey(0)#time in ms for a key to be pressed