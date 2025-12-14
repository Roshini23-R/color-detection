import cv2
redLower=(95,49,100)
redUpper=(154,225,225)
camera=cv2.VideoCapture(0)
while True:
    _,frame=camera.read()
    hsv=cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)
    mask=cv2.inRange(hsv,redLower,redUpper)
    mask=cv2.erode(mask,None,iterations=2)
    mask=cv2.dilate(mask,None,iterations=2)
    cnts=cv2.findContours(mask.copy(),cv2.RETR_EXTERNAL,
                          cv2.CHAIN_APPROX_SIMPLE)[-2]
    center=None
    if len(cnts)>0:
        c=max(cnts,key=cv2.contourArea)
        ((x,y),radius)=cv2.minEnclosingCircle(c)
        M=cv2.moments(c)
        if radius > 10:
            cv2.circle(frame,(int(x),int(y)),int(radius),(0,255,255),2)
            cv2.circle(frame,center,5,(0,0,255),-1)
            print(center,radius)
            if radius >250:
                print(stop)

    cv2.imshow("color detection",frame)
    key=cv2.waitKey(10)
    if key==27:
        break
    camera.release()
    cv2.destroyAllWindows()
    
        
