
import re
import unicodedata


def clean_text(text: str) -> str:
    """
    Clean extracted document text while preserving
    meaningful punctuation and paragraph structure.
    """
    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    if not text.strip():
        raise ValueError("Input text cannot be empty.")

    # Normalize Unicode characters.
    text = unicodedata.normalize("NFKC", text)

    # Normalize line endings.
    text = text.replace("\r\n", "\n").replace("\r", "\n")

    # Remove control characters except newlines and tabs.
    text = "".join(
        char for char in text
        if unicodedata.category(char) != "Cc"
        or char in "\n\t"
    )

    # Replace tabs with spaces.
    text = text.replace("\t", " ")

    # Remove trailing whitespace from each line.
    lines = [line.strip() for line in text.split("\n")]

    # Collapse multiple blank lines into one.
    text = "\n".join(lines)
    text = re.sub(r"\n{3,}", "\n\n", text)

    # Collapse repeated spaces.
    text = re.sub(r" {2,}", " ", text)

    return text.strip()
