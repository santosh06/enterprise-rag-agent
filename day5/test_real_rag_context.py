import sys
from pathlib import Path


project_root = Path(__file__).resolve().parent.parent

sys.path.insert(
    0,
    str(project_root)
)

sys.path.insert(
    0,
    str(project_root / "day5")
)


from rag_retriever import RAGRetriever
from context_builder import build_context


print("=" * 70)
print("CREATING ENTERPRISE RAG RETRIEVER")
print("=" * 70)


retriever = RAGRetriever()


print("\n" + "=" * 70)
print("INGESTING REAL DOCUMENTS")
print("=" * 70)


documents_directory = (
    project_root / "day3" / "documents"
)


retriever.ingest(
    str(documents_directory)
)


question = (
    "How many vacation days do employees get?"
)


print("\n" + "=" * 70)
print("USER QUESTION")
print("=" * 70)

print(f"\n{question}")


print("\n" + "=" * 70)
print("RETRIEVING RELEVANT CHUNKS")
print("=" * 70)


search_results = retriever.search(
    question,
    top_k=3,
    min_similarity=0.55
)


print(f"\nResults retrieved: {len(search_results)}")


print("\n" + "=" * 70)
print("BUILDING RAG CONTEXT")
print("=" * 70)


context = build_context(
    search_results
)


print("\nCONTEXT:\n")

print(context)