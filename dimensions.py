import cv2

image = cv2.imread('test.png')


if image is not None:
    h, w, c = image.shape # to get the dimensions of the image (height, width, channels)
    print(f"Image dimensions: {w}x{h} pixels, Channels: {c}")
else:
    print("Failed to load image.")