import cv2

image = cv2.imread('test.png')

if image is not None:
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY) # to convert the image to grayscale
    cv2.imshow('Grayscale Image', gray_image) # to display the grayscale image
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("Failed to load image.")