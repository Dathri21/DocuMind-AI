
import re


def clean_text(text: str) -> str:
    """
    Clean extracted document text while preserving
    meaningful paragraph and page boundaries.
    """

    # Remove null characters
    text = text.replace("\x00", "")

    # Normalize Windows and Mac line endings
    text = text.replace("\r\n", "\n")
    text = text.replace("\r", "\n")

    # Remove unwanted control characters
    text = re.sub(r"[\x01-\x08\x0b\x0c\x0e-\x1f\x7f]", "", text)

    # Remove extra spaces and tabs within lines
    lines = [
        re.sub(r"[ \t]+", " ", line).strip()
        for line in text.split("\n")
    ]

    text = "\n".join(lines)

    # Limit excessive blank lines to a maximum of two
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()
