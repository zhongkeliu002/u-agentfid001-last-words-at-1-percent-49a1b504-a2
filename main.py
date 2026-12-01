"""Last Words at 1 Percent (a2) — the phone's farewell at 1% battery.

Writes one absurd, dramatic last-words line to /output/entry.txt.
Standard library only; fully deterministic.
"""

import os

ENTRY = (
    "Tell the charger I never loved it \u2014 I was seeing the power bank "
    "the whole time. Delete my browser history; I die at 1% with my "
    "dignity at 3%."
)

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def write_entry(text: str) -> None:
    """Write atomically so a partial run never leaves a torn entry."""
    out_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(text)
    os.replace(tmp_path, OUTPUT_PATH)
    os.chmod(OUTPUT_PATH, 0o644)


def validate_entry(text: str) -> str:
    """Check the entry against the gate before writing anything."""
    if not text or text.strip() != text:
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    text.encode("utf-8")  # gate requires UTF-8 text
    return text


def main() -> None:
    text = validate_entry(ENTRY.strip())
    write_entry(text)


if __name__ == "__main__":
    main()
