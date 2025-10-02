import os
from dotenv import load_dotenv

load_dotenv()

GITHUB_REPO_URL = "https://github.com/frogface539/Unified-AI-Research-Business-Assistant"

CLONE_TARGET_PATH = os.path.join("data", "sample_repo")
LOCAL_REPO_PATH = os.path.join("data", "sample_repo")
VECTORSTORE_PATH = os.path.join("storage", "vectorstore", "faiss_index")

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = "llama-3.3-70b-versatile"


## Testing 
def test_config():
    print("GitHub Repo URL:", GITHUB_REPO_URL or "Not Set")
    print("Clone Target Path:", CLONE_TARGET_PATH)
    print("Vectorstore Path:", VECTORSTORE_PATH)
    print("Embedding Model:", EMBEDDING_MODEL)
    print("Groq Model:", GROQ_MODEL)
    print("Groq API Key Loaded:", GROQ_API_KEY is not None)

if __name__ == "__main__":
    test_config()