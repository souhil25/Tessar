import cv2

def preprocess_image(image_path):
    """Convert image to grayscale and enhance contrast for better OCR Accuracy"""
    
    img = cv2.imread(image_path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    _,thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)
    return thresh
    
