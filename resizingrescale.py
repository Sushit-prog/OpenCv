import cv2 as cv
#rescaling = midifing the images or videos's height and width to a perticular height or width
# img = cv.imread('inusoke.jpeg')
# cv.imshow('inosuke',img)

def rescaleFrame(frame,scale=0.75):
  width = int(frame.shape[1] * scale)
  height = int(frame.shape[0] * scale)
  dimensions = (width,height)

  return cv.resize(frame,dimensions,interpolation=cv.INTER_AREA)
def changeRes(width,height):
  #for live videos
  capture,set(3,width)
  capture,set(4,height)
#reading videos
capture = cv.VideoCapture('randomvideo.mp4')

while True:
  isTrue,frame = capture.read()#it will read the video frame by frame

  frame_resized = rescaleFrame(frame,scale=0.2)
  cv.imshow('Video Resized',frame_resized)

  if cv.waitKey(20) & 0xFF == ord('d'):#if d is pressed we will me taken out of the video
    break

capture.release()
cv.destroyAllWindows()