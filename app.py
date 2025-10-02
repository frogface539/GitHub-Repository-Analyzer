import streamlit as st
from pipeline import load_vectorstore
from llm import create_rag_chain

st.set_page_config(
    page_title="GitHub Repo Analyzer",
    layout="wide"
)

st.title("📦 GitHub Repository Analyzer")
st.write(
    "Ask questions about a GitHub repository and get detailed answers using the RAG pipeline."
)

with st.spinner("Loading vectorstore..."):
    vectorstore = load_vectorstore()
    rag_chain = create_rag_chain(vectorstore)

st.success("Vectorstore loaded successfully!")

query = st.text_input(
    "Enter your question about the GitHub repository:"
)

if query:
    with st.spinner("Fetching detailed answer from RAG pipeline..."):
        result = rag_chain.invoke({"query": query})
        answer = result["result"]

    st.subheader("Answer:")
    
    paragraphs = answer.split("\n")
    for para in paragraphs:
        if para.strip():
            st.write(para)
