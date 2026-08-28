def filter_context_results(
    search_results,
    min_similarity=0.55
):
    """
    Filter search results so only sufficiently
    relevant chunks are included in the RAG context.
    """

    filtered_results = []

    for result in search_results:

        similarity_score = result[
            "similarity_score"
        ]

        if similarity_score >= min_similarity:

            filtered_results.append(
                result
            )

    return filtered_results