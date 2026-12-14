#!/usr/bin/env python3
"""Write one short excuse text for a make.fun bounty entry."""

import os
import sys
from pathlib import Path

text = "The fog came in through the window and sat on my chest like a patient dog. I wasn't going to be the one to move."


def main() -> None:
    assert 1 <= len(text) <= 280
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    else:
        output_dir = os.environ.get("OUTPUT_DIR", "/output")
    folder = Path(output_dir)
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
