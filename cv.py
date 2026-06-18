import cv2

image_path = 'walll.jpeg' 

img = cv2.imread(image_path)
img_edge = cv2.Canny(img, 100, 200)

cv2.imshow('image_path',img)
cv2.imshow('image_edge',img_edge)
cv2.waitKey(0)