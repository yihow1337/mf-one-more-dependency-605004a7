#!/usr/bin/env python3
"""Write the competition artifact to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output).

The one-liner lives in entry.txt beside this file; LINE is a byte-identical
fallback so a bare checkout of main.py alone still emits the same artifact.
Output is deterministic: same bytes, no newline, every run.
"""

import os
import pathlib

LINE = (
    "I could write this helper in four lines, but my four lines get code "
    "review — its 600 transitive packages get an LGTM."
)


def main() -> None:
    src = pathlib.Path(__file__).resolve().parent / "entry.txt"
    text = src.read_text(encoding="utf-8").strip() if src.is_file() else ""
    if not text:  # missing, empty or whitespace-only file must never ship
        text = LINE

    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(text.encode("utf-8"))


if __name__ == "__main__":
    main()
