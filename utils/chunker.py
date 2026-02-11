from utils.pdf_loader import extract_pdf_text
import os

CHUNK_SIZE = 200
OVERLAP = 50

def chunk_text(text, chunk_size=CHUNK_SIZE, overlap=OVERLAP):
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        start = end - overlap

    return chunks


def get_chunks():
    raw_dir = "data/raw"
    all_chunks = []

    for file in os.listdir(raw_dir):
        if file.endswith(".pdf"):
            pdf_path = os.path.join(raw_dir, file)
            print(f"📄 Chunking: {file}")
            text = extract_pdf_text(pdf_path)
            chunks = chunk_text(text)
            all_chunks.extend(chunks)

    print(f"Total chunks created: {len(all_chunks)}")
    return all_chunks


if __name__ == "__main__":
    chunks = get_chunks()
    for i, chunk in enumerate(chunks, 1):
        print(f"\n--- Chunk {i} ---\n{chunk[:100]}")
