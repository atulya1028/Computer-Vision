import cv2
img = cv2.imread("/Users/atulyaagrawal/Desktop/captain-america.jpg",0)

print("Dimensions of the image: ",img.shape)

width = 400
height = 400
dim = (width, height)
resize = cv2.resize(img, dim)

cv2.imshow("window",resize)

cv2.waitKey(0)

cv2.destroyAllWindows()