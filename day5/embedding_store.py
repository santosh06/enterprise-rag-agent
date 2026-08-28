from similarity_calculator import cosine_similarity


class EmbeddingStore:

    def clear(self):

        self.records = []


    def __init__(self):

        self.records = []


    def add(
        self,
        chunk,
        embedding
    ):

        record = {
            "chunk_id": chunk.metadata["chunk_id"],
            "content": chunk.content,
            "metadata": chunk.metadata,
            "embedding": embedding
        }

        self.records.append(record)


    def add_many(
        self,
        chunks,
        embeddings
    ):

        if len(chunks) != len(embeddings):

            raise ValueError(
                "Number of chunks and embeddings must match"
            )

        for chunk, embedding in zip(
            chunks,
            embeddings
        ):

            self.add(
                chunk,
                embedding
            )


    def count(self):

        return len(self.records)


    def is_empty(self):

        return len(self.records) == 0


    def get_all(self):

        return self.records


    def search(
        self,
        query_embedding,
        top_k=3,
        min_similarity=0.0
    ):

        scored_results = []

        for record in self.records:

            similarity_score = cosine_similarity(
                query_embedding,
                record["embedding"]
            )

            if similarity_score < min_similarity:
                continue

            result = {
                "chunk_id": record["chunk_id"],
                "content": record["content"],
                "metadata": record["metadata"],
                "similarity_score": similarity_score
            }

            scored_results.append(result)

        scored_results.sort(
            key=lambda result: result["similarity_score"],
            reverse=True
        )

        unique_results = []

        seen_content = set()

        for result in scored_results:

            normalized_content = (
                result["content"]
                .strip()
                .lower()
            )

            if normalized_content in seen_content:
                continue

            seen_content.add(
                normalized_content
            )

            unique_results.append(
                result
            )

        return unique_results[:top_k]