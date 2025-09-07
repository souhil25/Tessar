# ✨ TESSAR – AI OCR App

[![Deploy to Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://share.streamlit.io/souhil25/TESSAR/main/app.py)

TESSAR is an **AI-powered OCR (Optical Character Recognition) app** built with  
**EasyOCR (PyTorch)** and **Streamlit**.  
# ✨ TESSAR – AI OCR App

TESSAR is an **AI-powered OCR (Optical Character Recognition) app** built with  
**[EasyOCR (PyTorch)]** and **[Streamlit]**.  

Upload an image → Get the extracted text instantly.  
Works with **multiple languages** and supports JPG/PNG images.

---

## 🚀 Features
- 🖼 Upload images (JPG, PNG)
- 🤖 Extract text using **AI (EasyOCR + PyTorch)**
- 🌍 Multi-language support
- 💻 Web-based GUI (Streamlit)
- 💾 Download extracted text as `.txt`

---

## 🛠 Installation

1. Clone this repo:
   ```bash
   git clone https://github.com/<your-username>/TESSAR.git
   cd TESSAR


Install dependencies:

pip install -r requirements.txt

▶️ Run the App

Start the Streamlit app with:

streamlit run app.py


The app will open in your browser at:

Local URL: http://localhost:8501

🌍 Language Support

By default, TESSAR extracts English text.
To enable more languages, edit ocr_model.py:

reader = easyocr.Reader(['en', 'fr', 'ar'])  # English, French, Arabic


Check EasyOCR language list
 for supported languages.

📷 Example

Upload this image 👇

And TESSAR will extract:

Hello World

💡 Why the name TESSAR?

The name TESSAR is inspired by Tesseract OCR, one of the earliest OCR engines.
Unlike the classical approach, TESSAR uses modern AI-based OCR (EasyOCR + PyTorch) for improved accuracy.

📜 License

This project is open-source under the MIT License.
Feel free to fork, modify, and use it in your own projects.