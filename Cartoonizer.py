import cv2
import os
from datetime import datetime

os.makedirs("captures", exist_ok=True)

def watercolorize(img):

    color = img
    for _ in range(4):  
        color = cv2.bilateralFilter(color, d=9, sigmaColor=75, sigmaSpace=75)


    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray_blur = cv2.medianBlur(gray, 7)

   
    edges = cv2.adaptiveThreshold(gray_blur, 255,
                                  cv2.ADAPTIVE_THRESH_MEAN_C,
                                  cv2.THRESH_BINARY,
                                  blockSize=9, C=5)

    
    watercolor = cv2.bitwise_and(color, color, mask=edges)

    return watercolor


cap = cv2.VideoCapture(0)

print("Press 's' to save a watercolor image, 'q' to quit.")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    watercolor_frame = watercolorize(frame)

    cv2.imshow("Original", frame)
    cv2.imshow("Watercolor", watercolor_frame)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('q'):  
        break
    elif key == ord('s'):
        filename = datetime.now().strftime("captures/watercolor_%Y%m%d_%H%M%S.png")
        cv2.imwrite(filename, watercolor_frame)
        print("Saved:", filename)

cap.release()
cv2.destroyAllWindows()
