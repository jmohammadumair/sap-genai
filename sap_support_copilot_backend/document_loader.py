from pathlib import Path
from pydantic import BaseModel


class Document(BaseModel):
    content: str
    source: str
    title: str


def load_document(file_path: str) -> Document:
    path = Path(file_path)

    content = path.read_text(encoding="utf-8")

    title = path.stem.replace("-", " ").title()

    return Document(
        content=content,
        source=str(path),
        title=title,
    )
    
def load_knowledge_base(directory: str) -> list[Document]:
    path = Path(directory)

    documents = []

    for file_path in path.glob("*.md"):
        document = load_document(str(file_path))
        documents.append(document)

    return documents

if __name__ == "__main__":
    documents = load_knowledge_base("knowledge_base")

    print(f"Loaded {len(documents)} document(s)\n")

    for document in documents:
        print(f"Title: {document.title}")
        print(f"Source: {document.source}")
        print("-" * 50)