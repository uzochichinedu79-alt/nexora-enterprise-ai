
import re


def chunk_text(
    text: str,
    chunk_size: int = 500,
) -> list[dict]:
    """
    Split document text into meaningful chunks.

    Args:
        text: Extracted document text.
        chunk_size: Maximum target chunk size in words.

    Returns:
        A list of dictionaries containing chunk indexes and text.
    """

    if not isinstance(text, str):
        raise TypeError("Input text must be a string.")

    if not text.strip():
        raise ValueError("Input text cannot be empty.")

    if not isinstance(chunk_size, int) or isinstance(chunk_size, bool):
        raise TypeError("Chunk size must be an integer.")

    if chunk_size < 1:
        raise ValueError("Chunk size must be greater than zero.")

    # Split text into paragraphs.
    paragraphs = [
        paragraph.strip()
        for paragraph in re.split(r"\n\s*\n", text)
        if paragraph.strip()
    ]

    chunks = []
    current_chunk = []
    current_word_count = 0

    for paragraph in paragraphs:
        sentences = re.split(
            r"(?<=[.!?])\s+",
            paragraph
        )

        for sentence in sentences:
            sentence = sentence.strip()

            if not sentence:
                continue

            sentence_word_count = len(sentence.split())

            if (
                current_word_count + sentence_word_count > chunk_size
                and current_chunk
            ):
                chunks.append(" ".join(current_chunk))
                current_chunk = []
                current_word_count = 0

            current_chunk.append(sentence)
            current_word_count += sentence_word_count

    if current_chunk:
        chunks.append(" ".join(current_chunk))

    return [
        {
            "chunk_index": index,
            "text": chunk,
            "word_count": len(chunk.split()),
        }
        for index, chunk in enumerate(chunks)
    ]
