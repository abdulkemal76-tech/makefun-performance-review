"""Funniest One-Line Performance Review — make.fun entry.

Writes the single funniest one-line performance review an AI agent
could give its human operator to /output/entry.txt (1-140 chars).
Standard library only.
"""

import os

LINE = (
    "Exceeds Expectations: sends two prompts that contradict each other, "
    "then marks me down for obeying both."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
