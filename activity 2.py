import cv2
image=cv2.imread("OIP.jpg")
grays=cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
resize=cv2.resize(grays, (800,500))
cv2.imshow("Grayscaled", resize)
keys=cv2.waitKey(0)
if keys==ord('s'):
    cv2.imwrite("resizeflower.jpg", resize)
    print("Image saved as resizeflower.jpg")
else:
    print("Image not saved")
cv2.destroyAllWindows