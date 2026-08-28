from sentence_transformers import SentenceTransformer


class EmbeddingModel:

    def __init__(
        self,
        model_name: str = "all-MiniLM-L6-v2"
    ):

        print(f"Loading embedding model: {model_name}")

        self.model = SentenceTransformer(
            model_name
        )

        self.model_name = model_name

        print("Embedding model loaded successfully!")


    def embed_text(
        self,
        text: str
    ):

        embedding = self.model.encode(
            text
        )

        return embedding


    def embed_texts(
        self,
        texts: list[str]
    ):

        embeddings = self.model.encode(
            texts
        )

        return embeddings