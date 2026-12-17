"""The Cat's One-Line Resignation Letter — make.fun entry.

Writes one formal resignation line, in the voice of a house cat who has
kept the books on late meals, an unreliable lap, and a litter box left
long enough to interest archaeologists, to ``entry.txt`` in the output
directory named by ``MAKEFUN_OUTPUT_DIR`` (falling back to ``/output``).
No input files are needed, so ``MAKEFUN_INPUT_DIR`` is not consulted.
"""

import os
from pathlib import Path

# The resignation itself: a stiff opening, a terse exit survey naming
# the real frictions of the job, and a sign-off that quietly reverses
# who was being house-trained all along.
RESIGNATION = (
    "I hereby resign as your cat. Exit survey: meals late, "
    "lap intermittent, litter archaeological; you were, on balance, "
    "barely house-trained."
)


def check_letter(text: str) -> None:
    """Hold the line to the bounty gate before it leaves the house."""
    if "\n" in text or "\r" in text:
        raise ValueError("the resignation must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError("the resignation must be 1 to 200 characters")
    if len(text.split()) > 25:
        raise ValueError("the resignation must be at most 25 words")
    if not text.strip():
        raise ValueError("the resignation must not be only whitespace")


def main() -> None:
    check_letter(RESIGNATION)
    # An empty override counts as no override; the counter is /output.
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    output_dir = Path(configured) if configured else Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    # Exact bytes, no trailing newline: the note on the counter ends
    # where the cat stopped writing.
    (output_dir / "entry.txt").write_bytes(RESIGNATION.encode("utf-8"))


if __name__ == "__main__":
    main()
