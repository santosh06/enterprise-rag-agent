from day3.document_model import Document
from day4.text_cleaner import clean_text
from day4.sentence_document_chunker import (
    chunk_document_by_sentences
)
from day3.document_model import Document

def process_documents(
    documents: list[Document],
    chunk_size: int = 160,
    chunk_overlap: int = 80
) -> list[Document]:

    all_chunks = []

    for document in documents:

        # Clean the document content
        cleaned_content = clean_text(
            document.content
        )

        # Create a cleaned Document object
        cleaned_document = Document(
            content=cleaned_content,
            metadata=document.metadata.copy()
        )

        # Create sentence-aware chunks
        chunks = chunk_document_by_sentences(
            cleaned_document,
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap
        )

        # Add chunks from this document
        all_chunks.extend(chunks)

    return all_chunks