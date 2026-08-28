from pathlib import Path

from day3.loaders.document_loader import load_document
from day3.document_model import Document


def load_directory(directory_path: str) -> list[Document]:
    path = Path(directory_path)

    all_documents = []

    for file_path in sorted(path.iterdir()):

        if not file_path.is_file():
            continue

        try:
            documents = load_document(str(file_path))
            all_documents.extend(documents)

        except ValueError as error:
            print(f"Skipping {file_path.name}: {error}")

    return all_documents