import easyocr

reader = easyocr.Reader(['en'])

def extract_text(image_path):
    """Extract text from an image"""

    results = reader.readtext(image_path)
    text = " ".join([txt for (_, txt, _) in results])
    return text
