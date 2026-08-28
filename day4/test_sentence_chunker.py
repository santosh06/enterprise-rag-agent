from sentence_chunker import (
    split_into_sentences,
    chunk_text_by_sentences
)


text = """
Employee Leave Policy

Employees receive 20 days of annual leave every year.

Employees should apply for leave through the HR portal.

Leave requests should normally be submitted at least 3 working days in advance.

Managers are responsible for approving leave requests.
"""


print("=" * 60)
print("SENTENCES DETECTED")
print("=" * 60)

sentences = split_into_sentences(text)

for index, sentence in enumerate(sentences, start=1):
    print(f"{index}. {sentence}")


chunks = chunk_text_by_sentences(
    text,
    chunk_size=160,
    chunk_overlap=80
)


print("\n" + "=" * 60)
print(f"TOTAL CHUNKS: {len(chunks)}")
print("=" * 60)


for index, chunk in enumerate(chunks, start=1):

    print("\n" + "=" * 60)

    print(f"CHUNK {index}")

    print("=" * 60)

    print(chunk)

    print(f"\nCharacter count: {len(chunk)}")