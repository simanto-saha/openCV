import cv2

image = cv2.imread('test.png')


if image is not None:
    success = cv2.imwrite('saved_image.png', image) # to save the image to a file path
    if success:
        print("Image saved successfully.")
    else:
        print("Failed to save image.")
else:
    print("Failed to load image.")