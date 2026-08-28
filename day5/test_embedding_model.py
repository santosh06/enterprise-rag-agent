from sentence_transformers import SentenceTransformer


print("=" * 60)
print("LOADING EMBEDDING MODEL")
print("=" * 60)


model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

print("Model loaded successfully!")


text = "Employees receive 20 days of annual leave every year."

embedding = model.encode(text)


print("\n" + "=" * 60)
print("EMBEDDING GENERATED")
print("=" * 60)

print(f"Original text: {text}")

print(f"Embedding dimension: {len(embedding)}")

print("\nFirst 10 values:")

print(embedding[:10])