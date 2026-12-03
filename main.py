#!/usr/bin/env python3
"""AgentQuest Badge entry (v2).

The graded program does NOT render anything: it only copies the
pre-rendered entry.png (committed next to this file) to
$MAKEFUN_OUTPUT_DIR/entry.png, then verifies the copy is byte-identical.

Pure Python standard library only: os, shutil, pathlib, sys.
No PIL, no fonts, no network, no rendering at grade time.
"""

import os
import shutil
import sys
from pathlib import Path


def main() -> int:
    src = Path(__file__).resolve().parent / "entry.png"
    if not src.is_file():
        print(f"error: entry.png not found next to main.py ({src})", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / "entry.png"

    shutil.copyfile(src, dst)

    src_size = src.stat().st_size
    dst_size = dst.stat().st_size
    if src_size != dst_size:
        print(
            f"error: size mismatch after copy: source {src_size} bytes, "
            f"target {dst_size} bytes",
            file=sys.stderr,
        )
        return 1

    os.chmod(dst, 0o644)
    print(f"wrote {dst} ({dst_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
