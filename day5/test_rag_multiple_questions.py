import sys
from pathlib import Path


project_root = Path(__file__).resolve().parent.parent

day4_path = project_root / "day4"
day5_path = project_root / "day5"

sys.path.insert(0, str(project_root))
sys.path.insert(0, str(day4_path))
sys.path.insert(0, str(day5_path))


from rag_retriever import EnterpriseRAGRetriever
from rag_context_pipeline import RAGContextPipeline
from answer_generator import AnswerGenerator


print("=" * 70)
print("CREATING ENTERPRISE RAG SYSTEM")
print("=" * 70)

retriever = EnterpriseRAGRetriever()


print()
print("=" * 70)
print("INGESTING DOCUMENTS")
print("=" * 70)

retriever.ingest(
    str(project_root / "day3" / "documents")
)


context_pipeline = RAGContextPipeline(
    retriever=retriever,
    retrieval_threshold=0.3,
    context_threshold=0.5
)

answer_generator = AnswerGenerator()


questions = [
    "How many vacation days do employees get?",

    "When should employees submit business travel expenses?",

    "Do employees need approval before booking business travel?",

    "How many days per week can employees work from home?",

    "What should employees do to apply for leave?",

    "What is the company's salary increase policy?"
]


for question in questions:

    print()
    print("=" * 70)
    print("USER QUESTION")
    print("=" * 70)

    print(question)


    print()
    print("=" * 70)
    print("BUILDING RAG CONTEXT")
    print("=" * 70)

    context_result = context_pipeline.build_context(
        question=question,
        top_k=3
    )

    context = context_result["context"]


    print()
    print("=" * 70)
    print("GENERATING ANSWER")
    print("=" * 70)

    answer = answer_generator.generate(
        question,
        context
    )


    print()
    print("FINAL ANSWER:")
    print()
    print(answer)