import streamlit as st
from utils.rag_pipeline import run_rag  # change to rag_answer if you renamed it

# -------------------- PAGE CONFIG --------------------
st.set_page_config(
    page_title="LLM SOC Assistant",
    page_icon="🛡️",
    layout="centered"
)

# -------------------- HEADER --------------------
st.title("🛡️ LLM-Based SOC Assistant")
st.caption("AI-powered Security Operations Center (SOC) assistant")

st.divider()

# -------------------- SESSION STATE --------------------
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# -------------------- CHAT HISTORY DISPLAY --------------------
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# -------------------- USER INPUT --------------------
user_query = st.chat_input("Ask a SOC-related question...")

if user_query:
    # Show user message
    st.session_state.chat_history.append(
        {"role": "user", "content": user_query}
    )

    with st.chat_message("user"):
        st.markdown(user_query)

    # Assistant response
    with st.chat_message("assistant"):
        with st.spinner("Analyzing SOC data..."):
            try:
                response = run_rag(user_query)
            except Exception as e:
                response = f"❌ Error: {str(e)}"

        st.markdown(response)

    # Save assistant response
    st.session_state.chat_history.append(
        {"role": "assistant", "content": response}
    )

# -------------------- SIDEBAR (OPTIONAL, CLEAN) --------------------
with st.sidebar:
    st.header("ℹ️ About")
    st.markdown(
        """
        **LLM SOC Assistant**
        
        - Retrieval-Augmented Generation (RAG)
        - FAISS Vector Search
        - Gemini LLM
        - SOC Incident Analysis
        
        🔒 Built for cybersecurity use-cases
        """
    )

    if st.button("🗑️ Clear Chat"):
        st.session_state.chat_history = []
        st.rerun()
