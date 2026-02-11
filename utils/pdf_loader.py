from pypdf import PdfReader
import os
import tempfile

RAW_DIR = "data/raw"

# ---------- V1: Existing (DO NOT CHANGE) ----------
def extract_pdf_text(pdf_path):
    reader = PdfReader(pdf_path)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""
    return text


# ---------- V2: NEW (Streamlit Upload Support) ----------
def extract_pdf_text_from_upload(uploaded_file):
    # Save uploaded file temporarily
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(uploaded_file.read())
        temp_path = tmp.name

    reader = PdfReader(temp_path)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""

    os.remove(temp_path)
    return text


# ---------- Local Test (unchanged) ----------
if __name__ == "__main__":
    pdf_found = False

    for file in os.listdir(RAW_DIR):
        if file.endswith(".pdf"):
            pdf_found = True
            pdf_path = os.path.join(RAW_DIR, file)
            print(f"\n📄 Reading: {file}")
            text = extract_pdf_text(pdf_path)
            print(text[:500])
            print("PDF parsed successfully ✅")

    if not pdf_found:
        print("❌ No PDF files found in data/raw/")
