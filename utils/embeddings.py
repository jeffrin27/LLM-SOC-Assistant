# utils/embeddings.py

import os
import faiss
import pickle
import numpy as np
from sentence_transformers import SentenceTransformer
from utils.chunker import get_chunks

VECTORSTORE_DIR = "vectorstore"
FAISS_INDEX_PATH = os.path.join(VECTORSTORE_DIR, "faiss.index")
CHUNKS_PATH = os.path.join(VECTORSTORE_DIR, "chunks.pkl")


def generate_embeddings():
    print("🔹 Loading chunks...")
    chunks = get_chunks()

    print("🔹 Loading embedding model...")
    model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

    print("🔹 Generating embeddings...")
    embeddings = model.encode(chunks, convert_to_numpy=True)

    # Create vectorstore folder
    os.makedirs(VECTORSTORE_DIR, exist_ok=True)

    # Create FAISS index
    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings)

    # Save FAISS index
    faiss.write_index(index, FAISS_INDEX_PATH)

    # Save chunks
    with open(CHUNKS_PATH, "wb") as f:
        pickle.dump(chunks, f)

    print(f"✅ Stored {len(chunks)} embeddings in FAISS at '{VECTORSTORE_DIR}/'")


if __name__ == "__main__":
    generate_embeddings()
