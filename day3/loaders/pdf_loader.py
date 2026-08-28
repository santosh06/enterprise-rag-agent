from pathlib import Path

from pypdf import PdfReader

from day3.document_model import Document


def load_pdf(file_path: str) -> list[Document]:
    path = Path(file_path)

    reader = PdfReader(path)

    documents = []

    for page_number, page in enumerate(reader.pages, start=1):
        content = page.extract_text() or ""

        document = Document(
            content=content,
            metadata={
                "source": path.name,
                "file_type": "pdf",
                "page": page_number
            }
        )

        documents.append(document)

    return documents