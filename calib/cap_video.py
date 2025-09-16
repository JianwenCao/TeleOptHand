import cv2
cap = cv2.VideoCapture(0)
while True:
    flag, frame = cap.read()
    assert flag, "Failed to read frame from camera"
    cv2.imshow('Camera Feed', frame)
    if cv2.waitKey(1) == 27:
        break
cap.release()
cv2.destroyAllWindows()