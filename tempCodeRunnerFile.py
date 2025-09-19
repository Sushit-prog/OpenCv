import numpy as np
import cv2 

cap = cv2.VideoCapture(0)

while True:
  ret, frame=cap.read()
  width = int(cap.get(3))
  height = int(cap.get(4))

  img = cv2.line(frame, (0,0), (width,height), (255,0,0), 10)#cv2.line(sourceimage, (0,0)->starting position, (width,height)-> ending position,(255,0,0)-> Color, 10->linethickness)
  img = cv2.line(frame, (0,height), (width,0), (0,255,0), 10)

  cv2.imshow('frame', img)
  
  if cv2.waitKey == ord('q'):
    break

cap.release()
cv2.destroyAllWindows()