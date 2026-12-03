"""One-Star Earth: An Alien's Verdict.

Writes a two-sentence one-star review of Earth, filed by a disappointed
alien tourist, to /output/entry.txt.
Gate: UTF-8 text, 1-250 characters, not only white space, at most two
sentences. The file is left world-readable (mode 0644) so the grader,
which reads outputs as another user, can read it.
"""

import os

REVIEW = (
    "The locals queue for hours to sit in metal boxes that barely move, "
    "and the hotel charged me for water that falls from the sky for free. "
    "One star; checkout alone took eighty years."
)

OUTPUT_PATH = "/output/entry.txt"


def count_sentences(text: str) -> int:
    """Count sentences by their terminators, ignoring the decimal-free text."""
    return sum(1 for ch in text if ch in ".!?") - text.count("...") * 2


def main() -> None:
    text = REVIEW.strip()
    assert 1 <= len(text) <= 250, f"review is {len(text)} chars, must be 1-250"
    assert count_sentences(text) <= 2, "review must stay within two sentences"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
