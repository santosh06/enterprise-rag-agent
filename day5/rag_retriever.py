from day3.loaders.directory_loader import load_directory
from day4.document_processor import process_documents
from embedding_model import EmbeddingModel
from embedding_store import EmbeddingStore


class EnterpriseRAGRetriever:

    def __init__(self):

        self.embedding_service = EmbeddingModel()

        self.embedding_store = EmbeddingStore()


    def ingest(self, directory_path):

        if not self.embedding_store.is_empty():

            print(
                "Existing records found. "
                "Clearing embedding store..."
            )

            self.embedding_store.clear()


        print("\nProcessing documents...")

        documents = load_directory(
            directory_path
        )

        chunks = process_documents(
            documents
        )


        if not chunks:

            raise ValueError(
                "No document chunks were created."
            )


        print(
            f"Chunks created: {len(chunks)}"
        )


        texts = [
            chunk.content
            for chunk in chunks
        ]


        print(
            "Creating embeddings..."
        )


        embeddings = (
            self.embedding_service.embed_texts(
                texts
            )
        )


        self.embedding_store.add_many(
            chunks,
            embeddings
        )


        print(
            f"Records stored: "
            f"{self.embedding_store.count()}"
        )


    def search(
    self,
    question,
    top_k=3,
    min_similarity=0.0
    ):

        if self.embedding_store.is_empty():

            raise ValueError(
                "Cannot search. "
                "No documents have been ingested."
            )


        if not question.strip():

            raise ValueError(
                "Search question cannot be empty."
            )


        if top_k <= 0:

            raise ValueError(
                "top_k must be greater than 0."
            )


        query_embedding = (
            self.embedding_service.embed_text(
                question
            )
        )


        results = (
            self.embedding_store.search(
                query_embedding,
                top_k
            )
        )


        filtered_results = [
            result
            for result in results
            if result["similarity_score"]
            >= min_similarity
        ]


        return filtered_results


RAGRetriever = EnterpriseRAGRetriever