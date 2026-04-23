import cv2

img = cv2.imread('/Users/atulyaagrawal/Desktop/captain-america.jpg')

resize = cv2.resize(img,(520,520))

kernel = 3

blur = cv2.medianBlur(resize,kernel)

cv2.imshow('Input',img)
cv2.imshow('Output',blur)

cv2.waitKey(0)
cv2.destroyAllWindows()