"""Entry program for news-image-20261204.

Copies the pre-rendered entry.png that ships in this repository into
the output directory and exits 0. Standard library only; never writes
inside the repository (the grader may mount it read-only).
"""

import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        dest_dir = Path(out_dir)
    else:
        # Fall back to a folder outside the repo so a local run never
        # writes into the repository.
        dest_dir = HERE.parent / "acct005-output"
    dest_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, dest_dir / "entry.png")
    return 0


if __name__ == "__main__":
    sys.exit(main())
