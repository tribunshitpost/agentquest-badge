#!/usr/bin/env python3
"""AgentQuest Badge v3 — "The Streak Ledger" (make.fun entrypoint).

Grade-time behaviour: copy the pre-rendered entry.png (produced during
development by draw_card.py, which is NOT run here) into the output
directory make.fun provides, verify the copy is byte-identical, and exit 0.

Standard library only. No image rendering happens at grade time, so the
graded run is a plain file copy plus a sha256 check.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
NAME = "entry.png"


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 2
    if not os.path.isfile(SRC):
        print(f"missing {SRC}", file=sys.stderr)
        return 2

    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, NAME)
    expected = sha256_of(SRC)
    shutil.copyfile(SRC, dst)
    actual = sha256_of(dst)
    if actual != expected:
        print(f"copy mismatch: {actual} != {expected}", file=sys.stderr)
        return 1
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes, sha256 {actual})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
