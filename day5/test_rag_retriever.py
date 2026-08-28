import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(PROJECT_ROOT))
sys.path.insert(0, str(PROJECT_ROOT / "day5"))


from rag_retriever import EnterpriseRAGRetriever


print("=" * 60)
print("CREATING ENTERPRISE RAG RETRIEVER")
print("=" * 60)


rag = EnterpriseRAGRetriever()


print("\n" + "=" * 60)
print("INGESTING DOCUMENTS")
print("=" * 60)


rag.ingest(
    "day3/documents"
)


question = (
    "How many vacation days "
    "do employees get?"
)


print("\n" + "=" * 60)
print("USER QUESTION")
print("=" * 60)

print(f"\n{question}")


print("\n" + "=" * 60)
print("RETRIEVING RELEVANT DOCUMENTS")
print("=" * 60)


results = rag.search(
    question,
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

    print(
        f"RANK {index}"
    )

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