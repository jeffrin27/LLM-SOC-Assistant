from utils.llm import ask_llm
from utils.retriever import retrieve_chunks

def run_rag(query: str) -> str:
    # 1. Retrieve relevant context from FAISS
    context = retrieve_chunks(query)

    # 2. Ask Gemini
    answer = ask_llm(context, query)

    return answer
