"""One Word for Monday.

Writes a single word to /output/entry.txt as a replacement name for Monday.
Standard library only. Deterministic: the same word on every run.
"""

import os

WORD = "Kickoff"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
