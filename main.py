"""Entry generator for "Name the Final Boss" (make.fun).

Writes the boss name to /output/entry.txt. Deterministic: no input,
no randomness, no clock, no network.
"""

from pathlib import Path

ENTRY = "The Final Deadline"  # three words, nothing else: no punctuation, no newline


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
