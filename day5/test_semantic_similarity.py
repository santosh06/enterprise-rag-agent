from sentence_transformers import SentenceTransformer
from sentence_transformers.util import cos_sim


print("=" * 60)
print("LOADING EMBEDDING MODEL")
print("=" * 60)


model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


query = "How many vacation days do employees get?"


documents = [
    "Employees receive 20 days of annual leave every year.",
    "Employees should apply for leave through the HR portal.",
    "Employees should use the company's approved travel booking system."
]


print("\n" + "=" * 60)
print("QUERY")
print("=" * 60)

print(query)


print("\n" + "=" * 60)
print("DOCUMENTS")
print("=" * 60)

for index, document in enumerate(documents, start=1):

    print(f"\nDOCUMENT {index}")
    print(document)


# Create embedding for the query
query_embedding = model.encode(
    query,
    convert_to_tensor=True
)


# Create embeddings for all documents
document_embeddings = model.encode(
    documents,
    convert_to_tensor=True
)


# Calculate similarity
similarity_scores = cos_sim(
    query_embedding,
    document_embeddings
)


print("\n" + "=" * 60)
print("SEMANTIC SIMILARITY RESULTS")
print("=" * 60)


for index, score in enumerate(
    similarity_scores[0],
    start=1
):

    print(
        f"\nDocument {index}: "
        f"{score.item():.4f}"
    )

    print(documents[index - 1])