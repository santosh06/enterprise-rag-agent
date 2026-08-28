from answer_generator import AnswerGenerator


generator = AnswerGenerator()


question = (
    "How many vacation days do employees get?"
)


context = """
SOURCE 1: leave_policy.txt

Employees receive 20 days of annual leave every year.
"""


print("=" * 70)
print("TESTING ANSWER GENERATOR")
print("=" * 70)


answer = generator.generate(
    question,
    context
)


print("\nQUESTION:")
print(question)


print("\n" + "=" * 70)
print("GENERATED ANSWER")
print("=" * 70)

print(answer)

print("\n" + "=" * 70)
print("EMPTY CONTEXT TEST")
print("=" * 70)


empty_context = ""


answer = generator.generate(
    question,
    empty_context
)


print("\nQUESTION:")
print(question)


print("\nANSWER:")
print(answer)