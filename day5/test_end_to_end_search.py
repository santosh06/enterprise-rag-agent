import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(PROJECT_ROOT))


from day3.loaders.directory_loader import load_directory
from day4.document_processor import process_documents
from day5.embedding_model import EmbeddingModel
from day5.embedding_store import EmbeddingStore
from day5.semantic_search import search


print("=" * 60)
print("PROCESSING REAL DOCUMENTS")
print("=" * 60)


documents = load_directory(
    "day3/documents"
)

chunks = process_documents(
    documents,
    chunk_size=160,
    chunk_overlap=80
)


print(f"\nChunks created: {len(chunks)}")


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
print("STORING EMBEDDINGS")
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
print("USER QUERY")
print("=" * 60)


query = "How many vacation days do employees get?"

print(f"\nQuestion: {query}")


print("\n" + "=" * 60)
print("CREATING QUERY EMBEDDING")
print("=" * 60)


query_embedding = embedding_model.embed_text(
    query
)


print(
    f"\nQuery embedding dimension: "
    f"{len(query_embedding)}"
)


print("\n" + "=" * 60)
print("SEARCHING REAL DOCUMENTS")
print("=" * 60)


results = search(
    query_embedding=query_embedding,
    chunk_embeddings=embeddings,
    chunks=chunks,
    top_k=3
)


print(
    f"\nResults returned: {len(results)}"
)


for index, result in enumerate(
    results,
    start=1
):

    print("\n" + "-" * 60)

    print(f"RANK {index}")

    print("-" * 60)

    print(
        f"Similarity Score: "
        f"{result['score']:.4f}"
    )

    print(
        f"Chunk ID: "
        f"{result['chunk'].metadata['chunk_id']}"
    )

    print(
        f"Source: "
        f"{result['chunk'].metadata['source']}"
    )

    print(
        "\nContent:"
    )

    print(
        result["chunk"].content
    )