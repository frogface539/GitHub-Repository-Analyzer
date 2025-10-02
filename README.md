# GitHub Repository Analyzer

A tool to ask questions about GitHub repositories and get detailed, structured answers using **Retrieval-Augmented Generation (RAG)**. No more digging through files or trying to understand complex codebases manually!

## Features

- Ask natural language questions about a GitHub repository.
- RAG pipeline retrieves relevant information from the repo.
- Supports vector store search with **FAISS** embeddings.
- Powered by **LangChain** and **Groq LLM**.
- Dark-themed **Streamlit** interface for comfortable use.

## Installation

1. Clone the repository:

```bash
git clone https://github.com/frogface539/GitHub-Repository-Analyzer
cd github-analyzer
````

2. Create and activate a virtual environment:

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Add your **GROQ API key** and model in `config.py`:

```python
GROQ_API_KEY = "your_api_key_here"
GROQ_MODEL = "llama-3-8b-instruct"
EMBEDDING_MODEL = "all-MiniLM-L6-v2"
```

## Usage

Run the Streamlit app:

```bash
streamlit run app.py
```

Enter your query in the input box and get detailed answers about the repository.

## Example Queries

* "How does the project save notes and reports?"
* "What is the role of `research_agent.py`?"
* "How is the RAG pipeline implemented in this repo?"

## Tech Stack

* **LangChain** for RAG and LLM orchestration
* **Groq LLM** for natural language processing
* **FAISS** for vector search
* **Streamlit** for the UI

## Connect with Me

Feel free to connect or reach out on LinkedIn: [Lakshay Jain](https://www.linkedin.com/in/lakshay-jain-a48979289/)
```
