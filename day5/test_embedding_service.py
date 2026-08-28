from embedding_model import EmbeddingModel


print("=" * 60)
print("CREATING EMBEDDING MODEL")
print("=" * 60)


embedding_model = EmbeddingModel()


print("\n" + "=" * 60)
print("TESTING SINGLE TEXT EMBEDDING")
print("=" * 60)


text = "Employees receive 20 days of annual leave every year."

embedding = embedding_model.embed_text(
    text
)


print(f"Text: {text}")

print(
    f"Embedding dimension: {len(embedding)}"
)

print(
    f"First 10 values: {embedding[:10]}"
)


print("\n" + "=" * 60)
print("TESTING MULTIPLE TEXT EMBEDDINGS")
print("=" * 60)


texts = [
    "Employees receive 20 days of annual leave every year.",
    "Employees must obtain manager approval before booking business travel.",
    "Employees may work from home up to two days per week."
]


embeddings = embedding_model.embed_texts(
    texts
)


print(
    f"Number of texts: {len(texts)}"
)

print(
    f"Number of embeddings: {len(embeddings)}"
)


for index, embedding in enumerate(
    embeddings,
    start=1
):

    print(
        f"\nEmbedding {index} dimension: "
        f"{len(embedding)}"
    )