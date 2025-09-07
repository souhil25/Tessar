from ocr_model import extract_text
import os

image_folder = "images"


for filename in os.listdir(image_folder):
    if filename.lower().endswith((".png", ".jpg", ".jpeg")):
        path = os.path.join(image_folder, filename)
        text = extract_text(path)
        print(f"---{filename}---")
        print(text)
        print("\n")
        