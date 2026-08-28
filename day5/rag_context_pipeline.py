from context_filter import filter_context_results
from context_builder import build_context


class RAGContextPipeline:

    def __init__(
        self,
        retriever,
        retrieval_threshold=0.3,
        context_threshold=0.55
    ):

        self.retriever = retriever

        self.retrieval_threshold = (
            retrieval_threshold
        )

        self.context_threshold = (
            context_threshold
        )


    def build_context(
        self,
        question,
        top_k=3
    ):

        search_results = self.retriever.search(
            question,
            top_k=top_k,
            min_similarity=self.retrieval_threshold
        )

        filtered_results = filter_context_results(
            search_results,
            min_similarity=self.context_threshold
        )

        context = build_context(
            filtered_results
        )

        return {
            "question": question,
            "search_results": search_results,
            "filtered_results": filtered_results,
            "context": context
        }