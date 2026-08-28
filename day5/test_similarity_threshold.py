import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(PROJECT_ROOT))
sys.path.insert(0, str(PROJECT_ROOT / "day5"))


from rag_retriever import RAGRetriever


print("=" * 70)
print("CREATING RAG RETRIEVER")
print("=" * 70)

retriever = RAGRetriever()


print("\n" + "=" * 70)
print("INGESTING DOCUMENTS")
print("=" * 70)

retriever.ingest(
    "day3/documents"
)


def test_search(
    question,
    top_k,
    min_similarity
):

    print("\n" + "=" * 70)

    print(f"QUESTION: {question}")

    print("=" * 70)

    print(f"Top K: {top_k}")

    print(
        f"Minimum Similarity: "
        f"{min_similarity}"
    )

    results = retriever.search(
        question,
        top_k=top_k,
        min_similarity=min_similarity
    )

    print(
        f"\nRESULTS RETURNED: "
        f"{len(results)}"
    )

    for index, result in enumerate(
        results,
        start=1
    ):

        print("\n" + "-" * 70)

        print(f"RANK {index}")

        print("-" * 70)

        print(
            f"Similarity Score: "
            f"{result['similarity_score']:.4f}"
        )

        print(
            f"Source: "
            f"{result['metadata']['source']}"
        )

        print("\nContent:")

        print(
            result["content"]
        )


print("\n" + "=" * 70)
print("TEST 1 — LOW THRESHOLD")
print("=" * 70)

test_search(
    question=(
        "How many vacation days "
        "do employees get?"
    ),
    top_k=3,
    min_similarity=0.30
)


print("\n" + "=" * 70)
print("TEST 2 — MEDIUM THRESHOLD")
print("=" * 70)

test_search(
    question=(
        "How many vacation days "
        "do employees get?"
    ),
    top_k=3,
    min_similarity=0.50
)


print("\n" + "=" * 70)
print("TEST 3 — HIGH THRESHOLD")
print("=" * 70)

test_search(
    question=(
        "How many vacation days "
        "do employees get?"
    ),
    top_k=3,
    min_similarity=0.70
)


print("\n" + "=" * 70)
print("TEST 4 — WORK FROM HOME")
print("=" * 70)

test_search(
    question=(
        "How many days per week "
        "can employees work from home?"
    ),
    top_k=3,
    min_similarity=0.60
)