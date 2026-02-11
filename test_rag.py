from utils.rag_pipeline import run_rag

query = "Multiple failed SSH login attempts from IP 192.168.1.10"

response = run_rag(query)

print(response)
