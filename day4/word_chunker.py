def chunk_text_by_words(
    text: str,
    chunk_size: int = 100,
    chunk_overlap: int = 20
) -> list[str]:

    if chunk_overlap >= chunk_size:
        raise ValueError(
            "chunk_overlap must be smaller than chunk_size"
        )

    words = text.split()

    chunks = []
    current_chunk = []
    current_length = 0

    for word in words:

        word_length = len(word)

        additional_length = word_length

        if current_chunk:
            additional_length += 1

        if current_length + additional_length > chunk_size:

            chunks.append(" ".join(current_chunk))

            overlap_words = []
            overlap_length = 0

            for existing_word in reversed(current_chunk):

                new_length = len(existing_word)

                if overlap_words:
                    new_length += 1

                if overlap_length + new_length > chunk_overlap:
                    break

                overlap_words.insert(0, existing_word)

                overlap_length += new_length

            current_chunk = overlap_words
            current_length = len(" ".join(current_chunk))

        current_chunk.append(word)

        if current_length > 0:
            current_length += 1

        current_length += word_length

    if current_chunk:
        chunks.append(" ".join(current_chunk))

    return chunks