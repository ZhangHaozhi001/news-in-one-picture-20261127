#!/usr/bin/env python3
"""Sum up 27 November's world news in one image.

The entry image, entry.png, is drawn by draw.py (in this repository) and
shipped beside this file. This program copies it to /output/entry.png —
the harness runs it twice and both runs write the same bytes, because
the source never changes. Standard library only; no network.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    src = Path(__file__).with_name("entry.png")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out_dir / "entry.png")


if __name__ == "__main__":
    main()
