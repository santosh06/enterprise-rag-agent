from day3.document_model import Document
from day4.word_chunker import chunk_text_by_words


def chunk_document(
    document: Document,
    chunk_size: int = 100,
    chunk_overlap: int = 20
) -> list[Document]:

    text_chunks = chunk_text_by_words(
        document.content,
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )

    document_chunks = []

    for chunk_number, chunk_text in enumerate(text_chunks, start=1):

        chunk_metadata = document.metadata.copy()

        chunk_metadata["chunk_number"] = chunk_number

        chunk_document = Document(
            content=chunk_text,
            metadata=chunk_metadata
        )

        document_chunks.append(chunk_document)

    return document_chunks