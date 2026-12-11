"""Entry for make.fun bounty: Your Dog's One-Line Yelp Review of Living With You.

Writes the one-line Yelp review (from the dog's point of view) to entry.txt
inside the directory named by MAKEFUN_OUTPUT_DIR, falling back to /output.
Standard library only.
"""

import os
from pathlib import Path

ENTRY = (
    "★★★☆☆: Mrs. Patel next door calls me handsome for free. "
    "At home, affection requires stealing one sock, dinner is punctual, "
    "and every chicken bone goes straight in the bin."
)

MIN_CHARS = 1
MAX_CHARS = 199


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    assert MIN_CHARS <= len(written) <= MAX_CHARS, (
        f"entry.txt must be {MIN_CHARS}-{MAX_CHARS} characters, "
        f"got {len(written)}"
    )
    assert written == ENTRY, "entry.txt content does not match the entry"
    assert "\n" not in written and "\r" not in written, (
        "entry.txt must be a single line with no newline characters"
    )
    assert written == written.strip(), (
        "entry.txt must not have leading or trailing whitespace"
    )
    print(f"Wrote {entry_path} ({len(written)} characters)")


if __name__ == "__main__":
    main()
