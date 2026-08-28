from text_chunker import chunk_text
from word_chunker import chunk_text_by_words
from sentence_chunker import chunk_text_by_sentences


text = """
Employee Leave Policy

Employees receive 20 days of annual leave every year.

Employees should apply for leave through the HR portal.

Leave requests should normally be submitted at least 3 working days in advance.

Managers are responsible for approving leave requests.
"""


def print_chunks(title: str, chunks: list[str]):

    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)

    print(f"TOTAL CHUNKS: {len(chunks)}")

    for index, chunk in enumerate(chunks, start=1):

        print("\n" + "-" * 70)
        print(f"CHUNK {index}")
        print("-" * 70)

        print(chunk)

        print(f"\nCharacter count: {len(chunk)}")


character_chunks = chunk_text(
    text,
    chunk_size=100,
    chunk_overlap=20
)

word_chunks = chunk_text_by_words(
    text,
    chunk_size=100,
    chunk_overlap=20
)

sentence_chunks = chunk_text_by_sentences(
    text,
    chunk_size=120,
    chunk_overlap=20
)


print_chunks(
    "1. CHARACTER-BASED CHUNKING",
    character_chunks
)

print_chunks(
    "2. WORD-AWARE CHUNKING",
    word_chunks
)

print_chunks(
    "3. SENTENCE-AWARE CHUNKING",
    sentence_chunks
)