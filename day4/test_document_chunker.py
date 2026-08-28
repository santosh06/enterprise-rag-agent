import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from day3.document_model import Document
from day4.document_chunker import chunk_document


document = Document(
    content="""
Employee Leave Policy

Employees receive 20 days of annual leave every year.

Employees should apply for leave through the HR portal.

Leave requests should normally be submitted at least 3 working days in advance.

Managers are responsible for approving leave requests.
""",
    metadata={
        "source": "leave_policy.pdf",
        "file_type": "pdf",
        "page": 1
    }
)


chunks = chunk_document(
    document,
    chunk_size=100,
    chunk_overlap=20
)


print(f"TOTAL CHUNKS: {len(chunks)}")


for chunk in chunks:

    print("\n" + "=" * 60)

    print(f"CHUNK {chunk.metadata['chunk_number']}")

    print("=" * 60)

    print("\nCONTENT:")
    print(chunk.content)

    print("\nMETADATA:")
    print(chunk.metadata)