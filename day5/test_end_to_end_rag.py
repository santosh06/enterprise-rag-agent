import sys
from pathlib import Path


project_root = Path(__file__).resolve().parent.parent

sys.path.insert(
    0,
    str(project_root)
)

sys.path.insert(
    0,
    str(project_root / "day3")
)

sys.path.insert(
    0,
    str(project_root / "day4")
)

sys.path.insert(
    0,
    str(project_root / "day5")
)


from rag_retriever import EnterpriseRAGRetriever
from rag_context_pipeline import RAGContextPipeline
from answer_generator import AnswerGenerator


print("=" * 70)
print("CREATING ENTERPRISE RAG SYSTEM")
print("=" * 70)


retriever = EnterpriseRAGRetriever()

context_pipeline = RAGContextPipeline(
    retriever=retriever,
    retrieval_threshold=0.3,
    context_threshold=0.55
)

answer_generator = AnswerGenerator()


print("\n" + "=" * 70)
print("INGESTING DOCUMENTS")
print("=" * 70)


documents_path = (
    project_root
    / "day3"
    / "documents"
)

retriever.ingest(
    str(documents_path)
)


question = (
    "How many vacation days do employees get?"
)


print("\n" + "=" * 70)
print("USER QUESTION")
print("=" * 70)

print(question)


print("\n" + "=" * 70)
print("BUILDING RAG CONTEXT")
print("=" * 70)


context_result = (
    context_pipeline.build_context(
        question
    )
)


context = context_result["context"]


print("\n" + "=" * 70)
print("GENERATING ANSWER")
print("=" * 70)


answer = answer_generator.generate(
    question,
    context
)


print("\nFINAL ANSWER:\n")

print(answer)