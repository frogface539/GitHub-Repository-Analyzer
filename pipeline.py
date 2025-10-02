import os
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
import utils, config

def build_vectorstore(repo_path: str, vectorstore_path: str = config.VECTORSTORE_PATH) -> FAISS:

    files = utils.walk_repo(repo_path)
    print(f"found {len(files)} code files")

    contents = [content for _, content in files]
    chunks = utils.chunk_texts(contents)
    print(f"Total chunks created: {len(chunks)}")

    embeddings = HuggingFaceEmbeddings(model_name = config.EMBEDDING_MODEL)

    vectorstore = FAISS.from_texts(chunks, embeddings)

    os.makedirs(os.path.dirname(vectorstore_path), exist_ok=True)
    vectorstore.save_local(vectorstore_path)
    print(f"Vectorstore saved at: {vectorstore_path}")

    return vectorstore

VECTORSTORE_PATH = os.path.join("storage", "vectorstore", "faiss_index")

def load_vectorstore():

    embeddings = HuggingFaceEmbeddings(model_name=config.EMBEDDING_MODEL)
    
    if not os.path.exists(VECTORSTORE_PATH):
        raise FileNotFoundError(f"Vectorstore not found at {VECTORSTORE_PATH}. Please create it first.")
    
    vectorstore = FAISS.load_local(
        VECTORSTORE_PATH, 
        embeddings,
        allow_dangerous_deserialization=True  
    )
    print(f"Vectorstore loaded from: {VECTORSTORE_PATH}")
    return vectorstore

if __name__ == "__main__":
    
    repo_path = None
    if config.GITHUB_REPO_URL:
        repo_path = utils.clone_repo(config.GITHUB_REPO_URL, config.CLONE_TARGET_PATH)
    elif os.path.exists(config.LOCAL_REPO_PATH):
        repo_path = config.LOCAL_REPO_PATH

    if not repo_path or not os.path.exists(repo_path):
        raise ValueError("No valid repository found. Set LOCAL_REPO_PATH or GITHUB_REPO_URL in config.py")
    
    vectorstore = build_vectorstore(repo_path)
    
    query = "How does the project save notes and reports?"
    print(f"\nQuery: {query}")
    
    docs = vectorstore.similarity_search(query, k=3)
    for i, doc in enumerate(docs, 1):
        print(f"\n--- Doc {i} ---\n{doc.page_content[:500]}...\n")