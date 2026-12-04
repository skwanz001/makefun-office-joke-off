#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry.

Writes one original office-life joke, exactly one sentence and under
200 characters, to /output/entry.txt. Standard library only.
"""

import os

JOKE = (
    "The office plant has survived three rounds of layoffs, two CEOs, "
    "and one flood, which is why HR just made it team lead."
)


def main() -> None:
    assert 1 <= len(JOKE) <= 199, f"joke must be 1-199 chars, got {len(JOKE)}"
    assert JOKE.strip(), "joke must not be only whitespace"
    # Exactly one sentence: a single terminal period, no other sentence ends.
    assert JOKE.count(".") == 1 and JOKE.endswith("."), "joke must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
