import os
from git import Repo
from langchain.text_splitter import RecursiveCharacterTextSplitter
import config

def clone_repo(repo_url: str, target_dir: str) -> str:

    if os.path.exists(target_dir) and os.listdir(target_dir):
        print(f"Repo already exists at {target_dir}, skipping clone")
        return target_dir
    
    print(f"Cloning {repo_url} into {target_dir}..")
    Repo.clone_from(repo_url, target_dir)


def walk_repo(repo_path: str, file_extensions=None) -> list:

    if file_extensions is None:
        file_extensions = [".py", ".js", ".java", ".ts", ".md", ".txt"]

    all_files = []
    for root, _, files in os.walk(repo_path):
        for file in files:
            if any(file.endswith(ext) for ext in file_extensions):
                try:
                    file_path = os.path.join(root, file)
                    with open(file_path, "r", encoding="utf-8") as f:
                        content = f.read()
                    all_files.append((file_path, content))
                except Exception as e:
                    print(f"Failed to read {file_path}: {e}")
    return all_files

def chunk_texts(file_contents: list, chunk_size=500, chunk_overlap=50) -> list:

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", " ", ""]
    )
    
    chunks = []
    for content in file_contents:
        chunks.extend(text_splitter.split_text(content))
    
    return chunks


##Testing
if __name__ == "__main__":
    repo_path = None
    if config.GITHUB_REPO_URL:
        repo_path = clone_repo(config.GITHUB_REPO_URL, config.CLONE_TARGET_PATH)
    elif os.path.exists(config.LOCAL_REPO_PATH):
        repo_path = config.LOCAL_REPO_PATH
    
    if not repo_path or not os.path.exists(repo_path):
        raise ValueError("No valid repository found. Set LOCAL_REPO_PATH or GITHUB_REPO_URL in config.py")

    files = walk_repo(repo_path)
    print(f"Found {len(files)} code files.")
    for fp, _ in files[:3]:
        print("File:", fp)
    
    contents = [content for _, content in files]
    chunks = chunk_texts(contents)
    print(f"Total chunks created: {len(chunks)}")
    if chunks:
        print("Sample chunk:\n", chunks[0][:200], "...")
