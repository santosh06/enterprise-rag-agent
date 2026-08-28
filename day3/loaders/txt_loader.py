from pathlib import Path

from day3.document_model import Document


def load_txt(file_path: str) -> Document:
    path = Path(file_path)

    with path.open("r", encoding="utf-8") as file:
        content = file.read()

    return Document(
    content=content,
    metadata={
        "source": path.name,
        "file_type": "txt",
        "page": None
    }
)