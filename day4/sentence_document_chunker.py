from day3.document_model import Document
from day4.sentence_chunker import chunk_text_by_sentences


def create_chunk_id(
    source: str,
    page: int | None,
    chunk_number: int
) -> str:
    """
    Create a readable and unique ID for a document chunk.
    """

    return f"{source}_page_{page}_chunk_{chunk_number}"


def chunk_document_by_sentences(
    document: Document,
    chunk_size: int = 160,
    chunk_overlap: int = 80
) -> list[Document]:

    text_chunks = chunk_text_by_sentences(
        document.content,
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )

    document_chunks = []

    for chunk_number, chunk_text in enumerate(
        text_chunks,
        start=1
    ):

        # Copy original metadata
        chunk_metadata = document.metadata.copy()

        # Add chunk number
        chunk_metadata["chunk_number"] = chunk_number

        # Get document source and page
        source = chunk_metadata.get(
            "source",
            "unknown_source"
        )

        page = chunk_metadata.get(
            "page",
            None
        )

        # Create unique chunk ID
        chunk_metadata["chunk_id"] = create_chunk_id(
            source=source,
            page=page,
            chunk_number=chunk_number
        )

        # Create new Document object
        chunk = Document(
            content=chunk_text,
            metadata=chunk_metadata
        )

        document_chunks.append(chunk)

    return document_chunks