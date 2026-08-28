from retrieval_eval_data import EVALUATION_QUESTIONS


print("=" * 70)
print("RETRIEVAL EVALUATION DATASET")
print("=" * 70)

print(f"Total evaluation questions: {len(EVALUATION_QUESTIONS)}")

for item in EVALUATION_QUESTIONS:
    print("\nQuestion:")
    print(f"  {item['question']}")

    print("Expected keywords:")
    print(f"  {item['expected_keywords']}")