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
    if not SOURCE.is_file():
        print(f"entry image missing: {SOURCE}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        dest_dir = Path(out_dir)
    else:
        # Fall back to a folder outside the repo so a local run never
        # writes into the repository.
        dest_dir = HERE.parent / "acct005-output"
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / "entry.png"
    shutil.copyfile(SOURCE, dest)
    # Confirm the copy is byte-identical to the repo image; a partial
    # copy must fail loudly instead of handing the grader a bad file.
    if dest.read_bytes() != SOURCE.read_bytes():
        print("copied entry.png does not match the repo image", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
