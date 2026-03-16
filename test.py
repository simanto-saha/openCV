import cv2

image = cv2.imread('test.png') # to load the image from the file path

# image show korar jono imshow
# waitkey diye image show korar por kono key press howa porjonto wait kore thake
# destroyAllWindows diye sob window close kore dey

cv2.imshow('Test Image', image)
cv2.waitKey(0)
cv2.destroyAllWindows()

if image is not None:
    print("Image loaded successfully.")
else:
    print("Failed to load image.")