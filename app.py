import streamlit as st
from ocr_model import extract_text
import tempfile
from PIL import Image

st.set_page_config(page_title="AI OCR APP", page_icon="📝", layout="centered")

st.title("📝 AI OCR App")
st.write("Upload an image and extract text using **EasyOCR (PyTorch)** .")

uploaded_file = st.file_uploader("Upload an image", type=["png", "jpg", "jpeg"])

if uploaded_file:
    with tempfile.NamedTemporaryFile(delete=False) as tmp_file:
        tmp_file.write(uploaded_file.getbuffer())
        temp_path = tmp_file.name
    
    img = Image.open(uploaded_file)
    st.image(img, caption="Uploaded Image", use_column_width=True)

    with st.spinner("Extracting text..."):
        extracted_text = extract_text(temp_path)
    
    st.subheader("Extracted Text")
    st.text_area("Text Output", extracted_text, height=200)

    st.download_button(
        "Download Extracted Text",
        extracted_text,
        file_name="extracted_text.txt"
    )
