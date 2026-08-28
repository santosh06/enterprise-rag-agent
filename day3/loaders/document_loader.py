from pathlib import Path

from day3.loaders.txt_loader import load_txt
from day3.loaders.pdf_loader import load_pdf
from day3.document_model import Document


def load_document(file_path: str) -> list[Document]:
    path = Path(file_path)

    extension = path.suffix.lower()

    if extension == ".txt":
        document = load_txt(file_path)
        return [document]

    elif extension == ".pdf":
        return load_pdf(file_path)

    else:
        raise ValueError(
            f"Unsupported file type: {extension}"
        )