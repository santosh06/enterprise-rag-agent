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
from context_filter import filter_context_results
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
print("RETRIEVING CANDIDATE RESULTS")
print("=" * 70)


search_results = retriever.search(
    question,
    top_k=3,
    min_similarity=0.3
)


print(
    f"\nCandidate results: "
    f"{len(search_results)}"
)


for index, result in enumerate(
    search_results,
    start=1
):

    print(
        f"\n{index}. "
        f"{result['metadata']['source']}"
    )

    print(
        f"Similarity: "
        f"{result['similarity_score']:.4f}"
    )


print("\n" + "=" * 70)
print("FILTERING RESULTS FOR CONTEXT")
print("=" * 70)


filtered_results = filter_context_results(
    search_results,
    min_similarity=0.55
)


print(
    f"\nFiltered results: "
    f"{len(filtered_results)}"
)


print("\n" + "=" * 70)
print("BUILDING FINAL RAG CONTEXT")
print("=" * 70)


context = build_context(
    filtered_results
)


print("\nCONTEXT:\n")

print(context)