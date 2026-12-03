import cv2
image=cv2.imread('OIP.jpg')
cv2.namedWindow("Image loaded", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Image loaded", 500, 500)
cv2.imshow("Image loaded", image)
cv2.waitKey(0)
cv2.destroyAllWindows()
print("Image dimensions:", image.shape)
