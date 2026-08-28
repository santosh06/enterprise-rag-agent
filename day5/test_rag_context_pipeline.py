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
from rag_context_pipeline import RAGContextPipeline


print("=" * 70)
print("CREATING RAG RETRIEVER")
print("=" * 70)


retriever = RAGRetriever()


print("\n" + "=" * 70)
print("INGESTING DOCUMENTS")
print("=" * 70)


documents_directory = (
    project_root / "day3" / "documents"
)


retriever.ingest(
    str(documents_directory)
)


print("\n" + "=" * 70)
print("CREATING CONTEXT PIPELINE")
print("=" * 70)


pipeline = RAGContextPipeline(
    retriever=retriever,
    retrieval_threshold=0.3,
    context_threshold=0.55
)


question = (
    "How many vacation days do employees get?"
)


print("\n" + "=" * 70)
print("BUILDING RAG CONTEXT")
print("=" * 70)


result = pipeline.build_context(
    question,
    top_k=3
)


print(f"\nQuestion: {result['question']}")

print(
    f"Candidate results: "
    f"{len(result['search_results'])}"
)

print(
    f"Context results: "
    f"{len(result['filtered_results'])}"
)


print("\n" + "=" * 70)
print("FINAL CONTEXT")
print("=" * 70)

print(f"\n{result['context']}")