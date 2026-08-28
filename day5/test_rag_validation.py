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


test_cases = [
    {
        "question": "How many vacation days do employees get?",
        "expected": "20 days"
    },
    {
        "question": "When should employees submit business travel expenses?",
        "expected": "within 30 days"
    },
    {
        "question": "Do employees need approval before booking business travel?",
        "expected": "manager approval"
    },
    {
        "question": "How many days per week can employees work from home?",
        "expected": "two days"
    },
    {
        "question": "What should employees do to apply for leave?",
        "expected": "HR portal"
    },
    {
        "question": "What is the company's salary increase policy?",
        "expected": "I could not find enough information"
    }
]


passed = 0
failed = 0


print()
print("=" * 70)
print("RUNNING RAG VALIDATION TESTS")
print("=" * 70)


for index, test_case in enumerate(test_cases, start=1):

    question = test_case["question"]
    expected = test_case["expected"]


    print()
    print("-" * 70)
    print(f"TEST {index}")
    print("-" * 70)

    print(f"Question: {question}")
    print(f"Expected text: {expected}")


    context_result = context_pipeline.build_context(
        question=question,
        top_k=3
    )

    context = context_result["context"]


    answer = answer_generator.generate(
        question,
        context
    )


    print()
    print(f"Actual answer: {answer}")


    if expected.lower() in answer.lower():

        print()
        print("RESULT: PASS")

        passed += 1

    else:

        print()
        print("RESULT: FAIL")

        failed += 1


print()
print("=" * 70)
print("VALIDATION SUMMARY")
print("=" * 70)

print(f"Total tests: {len(test_cases)}")
print(f"Passed: {passed}")
print(f"Failed: {failed}")


if failed == 0:

    print()
    print("SUCCESS: All RAG validation tests passed!")

else:

    print()
    print("WARNING: Some RAG validation tests failed.")