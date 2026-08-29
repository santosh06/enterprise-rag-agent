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


# ---------------------------------------------------------
# 1. Evaluation helper
# ---------------------------------------------------------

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


# ---------------------------------------------------------
# 2. Find keyword ranks
# ---------------------------------------------------------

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
# 3. Reciprocal Rank
# ---------------------------------------------------------

def reciprocal_rank(rank):
    """
    Calculate reciprocal rank.

    Rank 1 -> 1.0
    Rank 2 -> 0.5
    Rank 3 -> 0.3333
    No relevant result -> 0.0
    """

    if rank is None:
        return 0.0

    return 1.0 / rank


# ---------------------------------------------------------
# 4. Find first relevant rank
# ---------------------------------------------------------

def calculate_first_relevant_rank(keyword_ranks):
    """
    Find the earliest rank at which any expected keyword
    appears in the retrieved results.
    """

    valid_ranks = [
        rank
        for rank in keyword_ranks.values()
        if rank is not None
    ]

    if not valid_ranks:
        return None

    return min(valid_ranks)


# ---------------------------------------------------------
# 5. Mean Reciprocal Rank
# ---------------------------------------------------------

def mean_reciprocal_rank(reciprocal_ranks):
    """
    Calculate the average reciprocal rank.
    """

    if not reciprocal_ranks:
        return 0.0

    return sum(reciprocal_ranks) / len(reciprocal_ranks)


# ---------------------------------------------------------
# 6. Calculate Hit@K
# ---------------------------------------------------------

def hit_at_k(results, expected_keywords, k):
    """
    Return 1 if all expected information is found
    within the top k retrieved results.
    Otherwise return 0.
    """

    # If no relevant information is expected,
    # success means that no chunks were retrieved.
    if not expected_keywords:
        return 1 if len(results) == 0 else 0

    # Only inspect the first k results.
    top_results = results[:k]

    # Combine the content from the top k results.
    retrieved_content = " ".join(
        result["content"]
        for result in top_results
    ).lower()

    # Every expected keyword must be present.
    for keyword in expected_keywords:

        if keyword.lower() not in retrieved_content:
            return 0

    return 1


# ---------------------------------------------------------
# 7. Create and populate the retriever
# ---------------------------------------------------------

print("=" * 70)
print("RAG RETRIEVAL EVALUATION")
print("=" * 70)

retriever = EnterpriseRAGRetriever()

retriever.ingest(
    str(project_root / "day3" / "documents")
)


# ---------------------------------------------------------
# 8. Evaluation configuration
# ---------------------------------------------------------

TOP_K = 3
MIN_SIMILARITY = 0.3

total_tests = 0
total_hits = 0

reciprocal_ranks = []


# ---------------------------------------------------------
# 9. Run evaluation questions
# ---------------------------------------------------------

for index, item in enumerate(EVALUATION_QUESTIONS, start=1):

    total_tests += 1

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

        # -------------------------------------------------
        # Display retrieved results
        # -------------------------------------------------

        for result in results:

            print("\n  Result:")
            print(f"  {result}")

        # -------------------------------------------------
        # Evaluate retrieval quality
        # -------------------------------------------------

        passed = evaluate_retrieval(
            results,
            expected_keywords
        )

        print(
            f"\nEvaluation: {'PASS' if passed else 'FAIL'}"
        )

        # -------------------------------------------------
        # Find keyword ranks
        # -------------------------------------------------

        keyword_ranks = find_keyword_ranks(
            results,
            expected_keywords
        )

        print(f"Keyword ranks: {keyword_ranks}")

        # -------------------------------------------------
        # Calculate Reciprocal Rank
        # -------------------------------------------------

        first_relevant_rank = calculate_first_relevant_rank(
            keyword_ranks
        )

        rr = reciprocal_rank(
            first_relevant_rank
        )

        reciprocal_ranks.append(rr)

        print(
            f"First relevant rank: "
            f"{first_relevant_rank}"
        )

        print(
            f"Reciprocal Rank: "
            f"{rr:.4f}"
        )

        # -------------------------------------------------
        # Calculate Hit@K
        # -------------------------------------------------

        hit = hit_at_k(
            results,
            expected_keywords,
            TOP_K
        )

        print(
            f"Hit@{TOP_K}: {hit}"
        )

        if hit == 1:
            total_hits += 1

    except Exception as error:

        print(
            f"Handled error: "
            f"{type(error).__name__}: {error}"
        )


# ---------------------------------------------------------
# 10. Calculate overall MRR
# ---------------------------------------------------------

mrr = mean_reciprocal_rank(
    reciprocal_ranks
)


# ---------------------------------------------------------
# 11. Calculate overall Hit@K
# ---------------------------------------------------------

overall_hit_rate = (
    total_hits / total_tests
    if total_tests > 0
    else 0.0
)


# ---------------------------------------------------------
# 12. Display overall MRR
# ---------------------------------------------------------

print("\n" + "=" * 70)
print("OVERALL MRR")
print("=" * 70)

print(
    f"MRR: {mrr:.4f}"
)

print(
    f"MRR: {mrr * 100:.2f}%"
)


# ---------------------------------------------------------
# 13. Display overall Hit@K
# ---------------------------------------------------------

print("\n" + "=" * 70)
print(f"OVERALL HIT@{TOP_K}")
print("=" * 70)

print(
    f"Total tests: {total_tests}"
)

print(
    f"Total hits: {total_hits}"
)

print(
    f"Hit@{TOP_K}: {overall_hit_rate:.2%}"
)


# ---------------------------------------------------------
# 14. Completion message
# ---------------------------------------------------------

print("\n" + "=" * 70)
print("RETRIEVAL EVALUATION COMPLETE")
print("=" * 70)