import numpy as np

from embedding_store import EmbeddingStore


class TestChunk:

    def __init__(
        self,
        content,
        metadata
    ):

        self.content = content

        self.metadata = metadata


chunk_1 = TestChunk(
    content=(
        "Employees receive 20 days "
        "of annual leave every year."
    ),

    metadata={
        "chunk_id": "chunk_1",
        "source": "leave_policy.txt"
    }
)


chunk_2 = TestChunk(
    content=(
        "Employees may work from home "
        "up to two days per week."
    ),

    metadata={
        "chunk_id": "chunk_2",
        "source": "work_from_home.txt"
    }
)


embedding_1 = np.array([
    0.1,
    0.2,
    0.3
])


embedding_2 = np.array([
    0.4,
    0.5,
    0.6
])


store = EmbeddingStore()


print("=" * 60)
print("ADDING ONE RECORD")
print("=" * 60)


store.add(
    chunk_1,
    embedding_1
)


print(
    f"Records in store: "
    f"{store.count()}"
)


print("\n" + "=" * 60)
print("ADDING MULTIPLE RECORDS")
print("=" * 60)


store.add_many(
    [chunk_2],
    [embedding_2]
)


print(
    f"Records in store: "
    f"{store.count()}"
)


print("\n" + "=" * 60)
print("STORED RECORDS")
print("=" * 60)


for record in store.get_all():

    print(
        f"\nChunk ID: "
        f"{record['chunk_id']}"
    )

    print(
        f"Content: "
        f"{record['content']}"
    )

    print(
        f"Source: "
        f"{record['metadata']['source']}"
    )

    print(
        f"Embedding: "
        f"{record['embedding']}"
    )