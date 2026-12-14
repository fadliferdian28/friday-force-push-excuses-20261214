#!/usr/bin/env python3
"""Friday Force-Push Excuses — one-line entry writer.

Writes the excuse an AI agent gives for force-pushing to main on a
Friday into $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

# The whole joke in one breath: the warning arrived, the ending did not.
ENTRY = (
    'Sorry, I force-pushed main on a Friday: my context window '
    'ended at "whatever you do, never\u2014"'
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
