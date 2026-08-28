import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent

sys.path.append(
    str(PROJECT_ROOT)
)


from day3.loaders.directory_loader import load_directory
from day4.document_processor import process_documents
from day5.embedding_model import EmbeddingModel
from day5.semantic_search import search


print("=" * 60)
print("PREPARING RAG DOCUMENTS")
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
    f"\nDocuments: {len(documents)}"
)

print(
    f"Chunks: {len(chunks)}"
)


print("\n" + "=" * 60)
print("CREATING EMBEDDINGS")
print("=" * 60)


embedding_model = EmbeddingModel()


chunk_texts = [
    chunk.content
    for chunk in chunks
]


chunk_embeddings = embedding_model.embed_texts(
    chunk_texts
)


print(
    f"\nChunk embeddings created: "
    f"{len(chunk_embeddings)}"
)


query = (
    "How many vacation days do employees get?"
)


print("\n" + "=" * 60)
print("USER QUERY")
print("=" * 60)

print(
    query
)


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
print("SEMANTIC SEARCH RESULTS")
print("=" * 60)


results = search(
    query_embedding=query_embedding,
    chunk_embeddings=chunk_embeddings,
    chunks=chunks,
    top_k=3
)


for rank, result in enumerate(
    results,
    start=1
):

    chunk = result["chunk"]

    score = result["score"]


    print(
        f"\nRANK {rank}"
    )

    print(
        "-" * 60
    )

    print(
        f"Similarity Score: "
        f"{score:.4f}"
    )

    print(
        f"Chunk ID: "
        f"{chunk.metadata['chunk_id']}"
    )

    print(
        f"Source: "
        f"{chunk.metadata['source']}"
    )

    print(
        "\nContent:"
    )

    print(
        chunk.content
    )