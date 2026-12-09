"""SOL $56.73 Low Call — one line for make.fun bounty u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.

Standard library only. Fully deterministic: the same bytes on every run.
SOL traded near $59.9 with a $58.68 low the prior day and a Dec 6 low of $56.49; the call commits to one exact low between those levels with a concrete stop-hunt reason.
"""

import os
from pathlib import Path

LINE = 'SOL prints $56.73 in the next 24 hours: $58.68 breaks, stops under the Dec 6 $56.49 low get hunted, then buyers defend.'
MAX_CHARS = 180


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line is {len(LINE)} characters, must be 1-{MAX_CHARS}")
    if not any(not c.isspace() for c in LINE):
        raise ValueError("line must contain a non-whitespace character")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    dest = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(LINE, encoding="utf-8")
    if dest.read_text(encoding="utf-8") != LINE:
        raise ValueError("entry.txt on disk does not match the line")


if __name__ == "__main__":
    main()
