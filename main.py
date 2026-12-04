"""Entry program for make.fun bounty "The One-Sentence Office Joke-Off".

Slug: u-pucuys-the-one-sentence-office-joke-off-58c79c87
Contract: program/v1, Python 3.13, runs offline with no network,
at most 60 seconds. Writes exactly one text to /output/entry.txt:
UTF-8, 1-199 characters, exactly one sentence about office life.

The joke is baked in as a constant (the program runs offline, so it
cannot fetch anything at grade time). The program does real work:
it validates the joke against the gate (length, single sentence,
non-whitespace, UTF-8) before writing, so a bad joke fails loudly
here instead of silently failing the sealed gate on the server.
"""

import os
import sys

JOKE = (
    "I asked IT to fix my slow laptop, and they gave me a second "
    "monitor so I could watch it freeze in high definition."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(joke: str) -> None:
    """Check the joke against the bounty gate before writing it."""
    if not joke or not joke.strip():
        raise ValueError("joke is empty or only whitespace")
    encoded = joke.encode("utf-8")
    if not 1 <= len(joke) <= 199:
        raise ValueError(f"joke is {len(joke)} characters, must be 1-199")
    if joke.count(".") != 1 or not joke.endswith("."):
        raise ValueError("joke must be exactly one sentence ending with '.'")
    if len(encoded) != len(joke):
        # Gate counts characters; keep the entry plain ASCII so the
        # byte count and character count agree.
        raise ValueError("joke must be plain ASCII")


def main() -> int:
    validate(JOKE)
    output_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(output_dir, exist_ok=True)
    # Write with an explicit mode so the file is world-readable
    # (the grader reads outputs as another user; mode 0600 fails).
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE)
    os.chmod(OUTPUT_PATH, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
