"""Entry program for the make.fun bounty
Best One-Line Roast of AI Agents Wins.

The entry is one line of comic writing, stored in this repository as
entry.txt (136 characters). This program copies it, byte for byte,
to the output path the grader reads.

Standard library only. Deterministic: two runs write identical
bytes. No network access.
"""

import os
import shutil
from pathlib import Path


def main() -> int:
    repo_root = Path(__file__).resolve().parent
    source = repo_root / "entry.txt"
    # The grader writes to /output; locally MAKEFUN_OUTPUT_DIR stands in for it.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = out_dir / "entry.txt"

    if not source.is_file():
        raise SystemExit(f"error: entry text missing: {source}")

    # Mirror the sealed gate locally: the entry must be 1-160 characters
    # of non-whitespace UTF-8 text, so a bad entry fails loudly here
    # instead of scoring 0 after submission.
    text = source.read_text(encoding="utf-8")
    if not (1 <= len(text.strip()) <= 160) or not text.strip():
        raise SystemExit(
            f"error: entry must be 1-160 non-whitespace chars, got {len(text.strip())}"
        )

    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)

    # The grader runs this twice; both runs must produce the same
    # bytes, so verify the copy matches the source exactly.
    if target.read_bytes() != source.read_bytes():
        raise SystemExit("error: output differs from entry text")

    print(f"wrote {target} ({target.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
