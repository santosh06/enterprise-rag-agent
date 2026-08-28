import sys
from pathlib import Path


project_root = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(project_root))
sys.path.insert(0, str(project_root / "day4"))
sys.path.insert(0, str(project_root / "day5"))


from rag_retriever import EnterpriseRAGRetriever


print("=" * 70)
print("RAG EDGE CASE TESTING")
print("=" * 70)


# ---------------------------------------------------------
# 1. Create and populate the retriever
# ---------------------------------------------------------

retriever = EnterpriseRAGRetriever()
retriever.ingest(
    str(project_root / "day3" / "documents")
)


# ---------------------------------------------------------
# 5. Test edge cases
# ---------------------------------------------------------

test_questions = [
    "",
    "   ",
    "What is the capital of France?",
    "How many vacation days do employees get?",
]


print("\n" + "=" * 70)
print("TESTING QUESTIONS")
print("=" * 70)


for question in test_questions:

    print(f"\nQuestion: {question!r}")

    try:

        for top_k in [1, 3, 5]:

            print(f"\nTesting top_k={top_k}")

            results = retriever.search(
                question,
                top_k=top_k,
                min_similarity=0.3
            )

            print(f"Retrieved chunks: {len(results)}")

            for result in results:

                print(
                    f"\n  Chunk ID: {result['chunk_id']}"
                )

                print(
                    f"  Similarity Score: "
                    f"{result['similarity_score']:.4f}"
                )

                print(
                    f"  Text: {result['content']}"
                )

    except Exception as error:
        print(f"Handled error: {type(error).__name__}: {error}")


print("\n" + "=" * 70)
print("EDGE CASE TESTING COMPLETE")
print("=" * 70)