
import re


def chunk_text(
    text: str,
    chunk_size: int = 500,
    overlap: int = 50,
) -> list[dict]:
    """
    Split document text into chunks with configurable overlap.

    Args:
        text: Extracted document text.
        chunk_size: Maximum target chunk size in words.
        overlap: Number of words shared between chunks.

    Returns:
        A list of dictionaries containing chunk indexes,
        text, and word counts.
    """

    if not isinstance(text, str):
        raise TypeError("Input text must be a string.")

    if not text.strip():
        raise ValueError("Input text cannot be empty.")

    if not isinstance(chunk_size, int) or isinstance(chunk_size, bool):
        raise TypeError("Chunk size must be an integer.")

    if not isinstance(overlap, int) or isinstance(overlap, bool):
        raise TypeError("Overlap must be an integer.")

    if chunk_size < 1:
        raise ValueError("Chunk size must be greater than zero.")

    if overlap < 0:
        raise ValueError("Overlap cannot be negative.")

    if overlap >= chunk_size:
        raise ValueError("Overlap must be smaller than chunk size.")

    # Split text into sentences.
    sentences = re.split(r"(?<=[.!?])\s+", text.strip())

    # Convert sentences into words.
    words = []

    for sentence in sentences:
        words.extend(sentence.split())

    chunks = []
    start = 0
    chunk_index = 0

    while start < len(words):
        end = min(start + chunk_size, len(words))

        chunk_words = words[start:end]

        chunks.append({
            "chunk_index": chunk_index,
            "text": " ".join(chunk_words),
            "word_count": len(chunk_words),
        })

        if end == len(words):
            break

        start = end - overlap
        chunk_index += 1

    return chunks
