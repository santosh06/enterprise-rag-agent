import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(PROJECT_ROOT))
sys.path.insert(0, str(PROJECT_ROOT / "day5"))


from rag_retriever import EnterpriseRAGRetriever


def print_results(question, results):

    print("\n" + "=" * 70)

    print(f"QUESTION: {question}")

    print("=" * 70)

    print(
        f"RESULTS RETURNED: {len(results)}"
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


print("=" * 70)

print("CREATING RAG RETRIEVER")

print("=" * 70)


rag = EnterpriseRAGRetriever()


print("\n" + "=" * 70)

print("TEST 1 — SEARCH BEFORE INGESTION")

print("=" * 70)


try:

    rag.search(
        "How many vacation days do employees get?"
    )

except ValueError as error:

    print(
        f"EXPECTED ERROR: {error}"
    )


print("\n" + "=" * 70)

print("INGESTING REAL DOCUMENTS")

print("=" * 70)


rag.ingest(
    "day3/documents"
)


print("\n" + "=" * 70)

print("TEST 2 — LEAVE POLICY")

print("=" * 70)


question_1 = (
    "How many vacation days do employees get?"
)


results_1 = rag.search(
    question_1,
    top_k=3,
    similarity_threshold=0.55
)


print_results(
    question_1,
    results_1
)


print("\n" + "=" * 70)

print("TEST 3 — TRAVEL POLICY")

print("=" * 70)


question_2 = (
    "When should employees submit "
    "business travel expenses?"
)


results_2 = rag.search(
    question_2,
    top_k=3,
    similarity_threshold=0.0
)


print_results(
    question_2,
    results_2
)


print("\n" + "=" * 70)

print("TEST 4 — WORK FROM HOME")

print("=" * 70)


question_3 = (
    "How many days per week "
    "can employees work from home?"
)


results_3 = rag.search(
    question_3,
    top_k=3,
    similarity_threshold=0.0
)


print_results(
    question_3,
    results_3
)


print("\n" + "=" * 70)

print("TEST 5 — EMPTY QUESTION")

print("=" * 70)


try:

    rag.search("")

except ValueError as error:

    print(
        f"EXPECTED ERROR: {error}"
    )


print("\n" + "=" * 70)

print("TEST 6 — DUPLICATE INGESTION")

print("=" * 70)


print("\nFirst ingestion record count:")

print(
    rag.embedding_store.count()
)


rag.ingest(
    "day3/documents"
)


print("\nRecord count after second ingestion:")

print(
    rag.embedding_store.count()
)