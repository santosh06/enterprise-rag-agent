import re


def split_into_sentences(text: str) -> list[str]:
    sentences = re.split(
        r"(?<=[.!?])\s+",
        text.strip()
    )

    return [
        sentence.strip()
        for sentence in sentences
        if sentence.strip()
    ]


def chunk_text_by_sentences(
    text: str,
    chunk_size: int = 100,
    chunk_overlap: int = 20
) -> list[str]:

    if chunk_overlap >= chunk_size:
        raise ValueError(
            "chunk_overlap must be smaller than chunk_size"
        )

    sentences = split_into_sentences(text)

    chunks = []
    current_chunk = []

    for sentence in sentences:

        candidate_chunk = " ".join(
            current_chunk + [sentence]
        )

        # If sentence fits, add it
        if len(candidate_chunk) <= chunk_size:
            current_chunk.append(sentence)
            continue

        # Save current chunk before starting a new one
        if current_chunk:
            chunks.append(" ".join(current_chunk))

        # Build overlap from complete sentences
        overlap_sentences = []
        overlap_length = 0

        for previous_sentence in reversed(current_chunk):

            sentence_length = len(previous_sentence)

            if overlap_sentences:
                sentence_length += 1

            if overlap_length + sentence_length > chunk_overlap:
                break

            overlap_sentences.insert(
                0,
                previous_sentence
            )

            overlap_length += sentence_length

        # Start new chunk with overlap
        current_chunk = overlap_sentences

        # Add current sentence
        current_chunk.append(sentence)

    # Add final chunk
    if current_chunk:
        chunks.append(" ".join(current_chunk))

    return chunks