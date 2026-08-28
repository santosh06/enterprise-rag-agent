import numpy as np

from embedding_store import EmbeddingStore


store = EmbeddingStore()


print("=" * 60)
print("ADDING TEST RECORDS")
print("=" * 60)


store.records = [
    {
        "chunk_id": "chunk_1",
        "content": "Employees receive 20 days of annual leave.",
        "metadata": {
            "source": "leave_policy.txt"
        },
        "embedding": np.array([1.0, 0.0, 0.0])
    },
    {
        "chunk_id": "chunk_2",
        "content": "Employees may work from home.",
        "metadata": {
            "source": "work_from_home.txt"
        },
        "embedding": np.array([0.0, 1.0, 0.0])
    },
    {
        "chunk_id": "chunk_3",
        "content": "Employees must obtain approval before travel.",
        "metadata": {
            "source": "travel_policy.txt"
        },
        "embedding": np.array([0.0, 0.0, 1.0])
    }
]


print(f"Records stored: {store.count()}")


query_embedding = np.array([
    0.9,
    0.1,
    0.0
])


print("\n" + "=" * 60)
print("SEARCHING EMBEDDING STORE")
print("=" * 60)


results = store.search(
    query_embedding,
    top_k=2
)


print(f"\nResults returned: {len(results)}")


for rank, result in enumerate(
    results,
    start=1
):

    print("\n" + "-" * 60)

    print(f"RANK {rank}")

    print("-" * 60)

    print(
        f"Similarity Score: "
        f"{result['similarity_score']:.4f}"
    )

    print(
        f"Chunk ID: "
        f"{result['chunk_id']}"
    )

    print(
        f"Source: "
        f"{result['metadata']['source']}"
    )

    print("\nContent:")

    print(
        result["content"]
    )