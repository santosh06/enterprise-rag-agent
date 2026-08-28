import sys
from pathlib import Path


# Add project root to Python path
PROJECT_ROOT = Path(__file__).resolve().parent.parent

sys.path.append(
    str(PROJECT_ROOT)
)


from day3.loaders.directory_loader import load_directory
from day4.document_processor import process_documents
from day5.embedding_model import EmbeddingModel


print("=" * 60)
print("LOADING AND PROCESSING DOCUMENTS")
print("=" * 60)


documents = load_directory(
    "day3/documents"
)


chunks = process_documents(
    documents,
    chunk_size=160,
    chunk_overlap=80
)


print(
    f"\nDocuments loaded: {len(documents)}"
)

print(
    f"Chunks created: {len(chunks)}"
)


print("\n" + "=" * 60)
print("LOADING EMBEDDING MODEL")
print("=" * 60)


embedding_model = EmbeddingModel()


print("\n" + "=" * 60)
print("GENERATING CHUNK EMBEDDINGS")
print("=" * 60)


chunk_texts = [
    chunk.content
    for chunk in chunks
]


embeddings = embedding_model.embed_texts(
    chunk_texts
)


print(
    f"\nChunks: {len(chunks)}"
)

print(
    f"Embeddings generated: {len(embeddings)}"
)


print("\n" + "=" * 60)
print("CHUNK EMBEDDING DETAILS")
print("=" * 60)


for index, (chunk, embedding) in enumerate(
    zip(chunks, embeddings),
    start=1
):

    print(
        f"\nCHUNK {index}"
    )

    print(
        f"Chunk ID: "
        f"{chunk.metadata['chunk_id']}"
    )

    print(
        f"Embedding dimension: "
        f"{len(embedding)}"
    )

    print(
        f"First 5 values: "
        f"{embedding[:5]}"
    )