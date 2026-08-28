from similarity_calculator import cosine_similarity


def search(
    query_embedding,
    chunk_embeddings,
    chunks,
    top_k=3
):

    results = []

    for chunk, chunk_embedding in zip(
        chunks,
        chunk_embeddings
    ):

        similarity_score = cosine_similarity(
            query_embedding,
            chunk_embedding
        )

        result = {
            "chunk": chunk,
            "score": similarity_score
        }

        results.append(result)


    results.sort(
        key=lambda result: result["score"],
        reverse=True
    )


    return results[:top_k]