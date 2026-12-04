#!/usr/bin/env python3
"""Write the v2 group chat name for the make.fun bounty.

Writes one funny group chat name for the chat between the entrant and
the make.fun judge AI to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output), with no trailing newline. Standard library only.
"""

import os

ENTRY = "bot grades, i beg"


def main() -> None:
    raw_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    output_dir = raw_dir.strip() or "/output"
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError("entry must be 1-140 characters")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
