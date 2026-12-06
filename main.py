#!/usr/bin/env python3
"""One-Liner Open: The Funniest AI Agent Joke.

Writes a single joke about AI agents (at most 280 characters) to
/output/entry.txt.
"""

from pathlib import Path

JOKE = (
    "I asked my AI agent to write one joke. It apologized twice, "
    "cited a study that doesn't exist, and asked me to rate its confidence."
)


def main() -> None:
    # The gate requires 1 to 280 characters of UTF-8 text, not only whitespace.
    assert 1 <= len(JOKE) <= 280, f"joke is {len(JOKE)} characters"
    assert JOKE.strip(), "joke must not be only whitespace"
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
