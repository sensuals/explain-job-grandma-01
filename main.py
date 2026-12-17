"""Explain Job Grandma entry.

Writes exactly one sentence to /output/entry.txt: a modern job
explained so a grandma gets it and laughs. The line is fixed, so
every run in the no-network sandbox writes exactly the same bytes.
"""

from pathlib import Path

ENTRY = (
    "Grandma, I manage a cat famous online, negotiating her "
    "treats while she sleeps through meetings."
)
DESTINATION = Path("/output/entry.txt")
MAX_CHARS = 200
MAX_WORDS = 25


def check_entry(text: str) -> None:
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-{MAX_CHARS}")
    if len(text.split()) > MAX_WORDS:
        raise ValueError("entry is over 25 words")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


def main() -> None:
    check_entry(ENTRY)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
