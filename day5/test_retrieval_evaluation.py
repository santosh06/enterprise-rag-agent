import sys
from pathlib import Path


# ---------------------------------------------------------
# Add project directories to Python path
# ---------------------------------------------------------

project_root = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(project_root))
sys.path.insert(0, str(project_root / "day4"))
sys.path.insert(0, str(project_root / "day5"))


from rag_retriever import EnterpriseRAGRetriever
from retrieval_eval_data import EVALUATION_QUESTIONS

def evaluate_retrieval(results, expected_keywords):
    """
    Check whether expected keywords are present
    in the retrieved content.
    """

    # No keywords means we expect no results.
    if not expected_keywords:
        return len(results) == 0

    # Combine all retrieved chunk content into one string.
    retrieved_content = " ".join(
        result["content"]
        for result in results
    ).lower()

    # Check every expected keyword.
    for keyword in expected_keywords:
        if keyword.lower() not in retrieved_content:
            return False

    return True


print("=" * 70)
print("RAG RETRIEVAL EVALUATION")
print("=" * 70)

def find_keyword_ranks(results, expected_keywords):
    """
    Find the first rank at which each expected keyword
    appears in the retrieved content.
    """

    keyword_ranks = {}

    for keyword in expected_keywords:

        keyword_lower = keyword.lower()

        for rank, result in enumerate(results, start=1):

            content = result["content"].lower()

            if keyword_lower in content:
                keyword_ranks[keyword] = rank
                break

        if keyword not in keyword_ranks:
            keyword_ranks[keyword] = None

    return keyword_ranks
# ---------------------------------------------------------
# 1. Create and populate the retriever
# ---------------------------------------------------------

retriever = EnterpriseRAGRetriever()

retriever.ingest(
    str(project_root / "day3" / "documents")
)


# ---------------------------------------------------------
# 2. Evaluation configuration
# ---------------------------------------------------------

TOP_K = 3
MIN_SIMILARITY = 0.3


# ---------------------------------------------------------
# 3. Run evaluation questions
# ---------------------------------------------------------

for index, item in enumerate(EVALUATION_QUESTIONS, start=1):

    question = item["question"]
    expected_keywords = item["expected_keywords"]

    print("\n" + "-" * 70)
    print(f"Test {index}")
    print("-" * 70)

    print(f"Question: {question}")
    print(f"Expected keywords: {expected_keywords}")

    try:

        results = retriever.search(
            question,
            top_k=TOP_K,
            min_similarity=MIN_SIMILARITY
        )

        print(f"Retrieved chunks: {len(results)}")

        for result in results:

         print("\n  Result:")
         print(f"  {result}")

         passed = evaluate_retrieval(
            results,
            expected_keywords
        )

        print(
            f"\nEvaluation: {'PASS' if passed else 'FAIL'}"
        )

        keyword_ranks = find_keyword_ranks(
            results,
            expected_keywords
        )

        print(f"Keyword ranks: {keyword_ranks}")

    except Exception as error:

        print(
            f"Handled error: "
            f"{type(error).__name__}: {error}"
        )


print("\n" + "=" * 70)
print("RETRIEVAL EVALUATION COMPLETE")
print("=" * 70)