import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

# Initialize Gemini client
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def ask_llm(context: str, query: str) -> str:
    prompt = f"""
You are a SOC (Security Operations Center) analyst.

Use the following context to answer the user's question.

Context:
{context}

Question:
{query}

Provide a clear, structured, security-focused answer.
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text
