#!/usr/bin/env python3
"""Copy the cat's honest review (text.txt) to the output directory."""
import os
import shutil
import sys


def main():
    # Output dir: MAKEFUN_OUTPUT_DIR, else /output, else the script directory.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "text.txt")
    # Verify the shipped line is valid UTF-8 text of 1-120 chars before copying.
    with open(src, "rb") as fp:
        raw = fp.read()
    text = raw.decode("utf-8")
    if not (1 <= len(text.rstrip("\n")) <= 120) or not text.strip():
        raise SystemExit("text.txt must be 1-120 chars of non-blank UTF-8 text")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")
    if os.path.abspath(src) == os.path.abspath(dst):
        return 0
    shutil.copyfile(src, dst)
    # Confirm the copy landed intact by comparing sizes.
    if os.path.getsize(dst) != os.path.getsize(src):
        raise SystemExit("copied entry.txt size mismatch")
    return 0


if __name__ == "__main__":
    sys.exit(main())
