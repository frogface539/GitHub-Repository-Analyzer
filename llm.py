import os
from langchain_groq import ChatGroq
from langchain.chains import RetrievalQA
from langchain_community.vectorstores import FAISS
from langchain.prompts import PromptTemplate
from langchain_community.chat_models import ChatOpenAI
import config
from pipeline import load_vectorstore

def get_groq_llm(model_name=config.GROQ_MODEL, api_key=config.GROQ_API_KEY):
    
    if not api_key:
        raise ValueError("GROQ_API_KEY not set in config.py or .env")

    llm = ChatGroq(
        model_name=model_name,
        api_key=api_key,
        temperature=0
    )
    return llm

def create_rag_chain(vectorstore: FAISS, llm=None) -> RetrievalQA:
    
    if llm is None:
        try:
            llm = get_groq_llm()
        except Exception as e:
            print(f"Groq API error: {e}")
            print("Falling back to ChatOpenAI for testing...")
            from langchain_community.chat_models import ChatOpenAI
            llm = ChatOpenAI(model_name="gpt-3.5-turbo", temperature=0)

    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

    chain = RetrievalQA.from_chain_type(
        llm=llm,
        retriever=retriever,
        chain_type="stuff",
        return_source_documents=True
    )
    return chain


if __name__ == "__main__":
    vectorstore = load_vectorstore()
    rag_chain = create_rag_chain(vectorstore)
    query = "How does the project save notes and reports?"
    print(f"\nQuery: {query}\n")
    result = rag_chain.invoke({"query": query})

    print("Answer:\n", result["result"][:500], "...")
    print("\nSources:")
    for doc in result["source_documents"]:
        print("-", doc.metadata.get("source", "Unknown"))
