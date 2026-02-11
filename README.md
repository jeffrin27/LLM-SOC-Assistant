LLM-Based SOC Assistant
AI-Powered Security Operations Center (SOC) Assistant using Context-Restricted RAG
 Overview

The LLM-Based SOC Assistant is a Retrieval-Augmented Generation (RAG) based AI system designed to assist Security Operations Center (SOC) analysts in analyzing cybersecurity incident reports.

Unlike generic LLM chatbots, this system:

Answers strictly from uploaded security reports

Prevents out-of-scope hallucinated responses

Operates under a domain-restricted security analyst role

This project demonstrates the integration of Large Language Models + Vector Search + Security domain constraints.

 Problem Statement

SOC analysts deal with long, complex incident reports and security logs.
Manual analysis is time-consuming and prone to oversight.

This project explores how LLMs combined with document-grounded retrieval can assist in:

Incident investigation

Threat analysis

Report summarization

Security workflow support

Key Features

Context-Restricted RAG Pipeline
Responses are generated only from retrieved document chunks.

 Hallucination Control
Out-of-scope questions are rejected instead of answered using external knowledge.

PDF-Based Incident Analysis
Supports structured analysis of cybersecurity incident reports.

 Role-Constrained Prompt Engineering
Model behaves strictly as a SOC analyst.

 Evidence-Based Responses
Answers reference exact context from the document.

LLM-Based SOC Assistant
AI-Powered Security Operations Center (SOC) Assistant using Context-Restricted RAG

System Architecture :

User Query
    ↓
PDF Upload
    ↓
Text Extraction
    ↓
Chunking (RecursiveCharacterTextSplitter)
    ↓
Embedding Generation
    ↓
FAISS Vector Store
    ↓
Similarity Retrieval
    ↓
LLM (Context-Grounded SOC Assistant)
    ↓
Security-Focused Response


Tech Stack:

Python
Streamlit (User Interface)
FAISS (Vector Database)
OpenAI / LLM API
LangChain Components
python-dotenv (Secure API management)

Demo:
data\assets\Screenshot 2026-02-11 100452.png

Installation & Setup
1) Clone Repository
git clone https://github.com/your-username/LLM_SOC_ASSISTANT.git
cd LLM_SOC_ASSISTANT

2) Create Virtual Environment
python -m venv venv
.\venv\Scripts\Activate   # Windows

3) Install Dependencies
pip install -r requirements.txt

4) Configure API Key

Create a .env file:

OPENAI_API_KEY=your_api_key_here

5) Run Application
python -m streamlit run app.py

Security Design Philosophy


This project follows:
Document-grounded generation
Context-only answering
Domain-restricted behavior
Prompt-level guardrails
Secure API key management
Security Design Philosophy

Future Improvements
Confidence scoring for answers
Multi-document support
LLM output verification layer
Evaluation metrics for hallucination detection
Integration with real-time log streams