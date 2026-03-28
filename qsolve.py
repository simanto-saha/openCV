# solve question\
import cv2

image = cv2.imread('test.png')

if image is not None:
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY) 
    cv2.imshow('Grayscale Image', gray)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    if gray is not None:
        name = input("name of saving gray image: ")
        image_save = cv2.imwrite(name, gray)

        




