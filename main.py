#!/usr/bin/env python3
"""Write one funny group chat name to /output/entry.txt.

Entry for the make.fun bounty "Name the Group Chat Between You and
the Judge AI": a single short name for the chat between a person and
the AI that scores these contests. Stdlib only, deterministic.
"""

import os
import stat
import sys

LINE = "The Judge Is Typing\u2026 and It's a No"


def main() -> int:
    os.umask(0o022)
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip() or "/output"
    if os.path.exists(out_dir) and not os.path.isdir(out_dir):
        raise NotADirectoryError(f"output dir is not a directory: {out_dir}")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    # chmod ONLY the file this program creates, never the output dir.
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
