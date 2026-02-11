from utils.rag_pipeline import rag_answer

if __name__ == "__main__":
    while True:
        query = input("\nAsk SOC Assistant (or type exit): ")
        if query.lower() == "exit":
            break

        response = rag_answer(query)
        print("\nSOC Assistant Response:\n", response)
