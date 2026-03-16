import cv2

image = cv2.imread('test.png') # to load the image from the file path

 
if image is not None:
    cv2.imshow('Test Image', image) # image show korar jono imshow
    cv2.waitKey(0) # waitkey diye image show korar por kono key press howa porjonto wait kore thake
    cv2.destroyAllWindows() # destroyAllWindows diye sob window close kore dey
else:
    print("Failed to load image.")


