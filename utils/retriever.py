import pickle
import faiss
from sentence_transformers import SentenceTransformer


# Load embedding model
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")


def load_vectorstore():
    # Load FAISS index
    index = faiss.read_index("vectorstore/faiss.index")

    # Load chunks
    with open("vectorstore/chunks.pkl", "rb") as f:
        chunks = pickle.load(f)

    return index, chunks


def retrieve_chunks(query: str, top_k: int = 5) -> str:
    """
    Retrieve top_k relevant chunks for a query
    """

    index, chunks = load_vectorstore()

    query_embedding = embedding_model.encode([query])
    distances, indices = index.search(query_embedding, top_k)

    retrieved_text = []
    for idx in indices[0]:
        retrieved_text.append(chunks[idx])

    return "\n\n".join(retrieved_text)
