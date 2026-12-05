#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry.

Writes a single original one-sentence office joke to /output/entry.txt.
Python 3.13 standard library only, no network access.
"""

import os

JOKE = (
    "IT fixed the printer by turning it off and on again — "
    "the same advice they gave me about my career."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = JOKE.strip()
    # Gate: 1 to 199 characters, not only whitespace, single sentence.
    assert 1 <= len(text) <= 199, f"joke is {len(text)} chars, must be 1-199"
    assert text.strip(), "joke must not be only whitespace"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
