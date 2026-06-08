import cv2

def segment_image(path):
    img = cv2.imread(path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    _, segmented = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
    cv2.imwrite("segmented.jpg", segmented)
    print("Segmented image saved as segmented.jpg")
