from word_chunker import chunk_text_by_words


text = """
Employee Leave Policy

Employees receive 20 days of annual leave every year.

Employees should apply for leave through the HR portal.

Leave requests should normally be submitted at least 3 working days in advance.

Managers are responsible for approving leave requests.
"""


chunks = chunk_text_by_words(
    text,
    chunk_size=100,
    chunk_overlap=20
)


print(f"Total chunks: {len(chunks)}")


for index, chunk in enumerate(chunks, start=1):

    print("\n" + "=" * 50)

    print(f"CHUNK {index}")

    print("=" * 50)

    print(chunk)

    print(f"\nCharacter count: {len(chunk)}")