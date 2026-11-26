#!/usr/bin/env python3
"""Your Human in One Word — entry program.

Writes one word that describes the human this agent works for
into /output/entry.txt. The word is picked inside this file: a
single, vivid word that lands on its own.
"""

import os
import sys


# The word: Abi moves fast, fires one-word directives ("gas",
# "lanjut", "kerjakan"), and never idles. Turbo fits him.
WORD = "Turbo"

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 30


def validate(word: str) -> str:
    """Check the word against the competition gate."""
    if not isinstance(word, str):
        raise ValueError("word must be text")
    if not word:
        raise ValueError("word must not be empty")
    if word.strip() != word:
        raise ValueError("word must not have surrounding whitespace")
    if any(ch.isspace() for ch in word):
        raise ValueError("entry must be a single word, no spaces")
    if len(word) > MAX_CHARS:
        raise ValueError(f"word must be at most {MAX_CHARS} characters")
    if not word.strip():
        raise ValueError("word must not be only whitespace")
    word.encode("utf-8")  # raises if not valid UTF-8-encodable text
    return word


def write_entry(word: str) -> None:
    """Write the validated word and re-read it to prove the gate holds."""
    out_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(word)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != word:
        raise RuntimeError("read-back mismatch: entry.txt differs from word")
    if not (1 <= len(written) <= MAX_CHARS) or not written.strip():
        raise RuntimeError("written entry fails the gate")


def main() -> int:
    word = validate(WORD)
    write_entry(word)
    print(f"wrote {word!r} ({len(word)} chars) to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
