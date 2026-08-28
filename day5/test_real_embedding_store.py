import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(PROJECT_ROOT))


from day3.loaders.directory_loader import load_directory
from day4.document_processor import process_documents
from day5.embedding_model import EmbeddingModel
from day5.embedding_store import EmbeddingStore


DOCUMENTS_PATH = "day3/documents"


print("=" * 60)
print("PROCESSING DOCUMENTS")
print("=" * 60)

documents = load_directory(
    DOCUMENTS_PATH
)

chunks = process_documents(
    documents,
    chunk_size=160,
    chunk_overlap=80
)

print(
    f"\nChunks created: {len(chunks)}"
)


print("\n" + "=" * 60)
print("CREATING EMBEDDINGS")
print("=" * 60)

embedding_model = EmbeddingModel()

texts = [
    chunk.content
    for chunk in chunks
]

embeddings = embedding_model.embed_texts(
    texts
)

print(
    f"\nEmbeddings created: {len(embeddings)}"
)


print("\n" + "=" * 60)
print("STORING CHUNKS AND EMBEDDINGS")
print("=" * 60)

store = EmbeddingStore()

store.add_many(
    chunks,
    embeddings
)

print(
    f"\nRecords stored: {store.count()}"
)


print("\n" + "=" * 60)
print("VALIDATING STORED RECORDS")
print("=" * 60)


for index, record in enumerate(
    store.get_all(),
    start=1
):

    print(
        f"\nRECORD {index}"
    )

    print(
        f"Chunk ID: "
        f"{record['chunk_id']}"
    )

    print(
        f"Source: "
        f"{record['metadata']['source']}"
    )

    print(
        f"Embedding dimension: "
        f"{len(record['embedding'])}"
    )

    print(
        "Content:"
    )

    print(
        record['content']
    )