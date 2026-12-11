#!/usr/bin/env python3
"""Entrypoint for 'One Image: The Fridge at 3 A.M.' -- v2, "Club Fridge"
(program/v1, python3.13).

The picture is drawn at build time by render.py (Pillow) and shipped in this
repository as entry.png. This entrypoint is stdlib-only: it copies the
pre-rendered entry.png into the grader's output directory and checks the
result is a whole PNG inside the gate caps (at most 1 MiB, 1024x1024).

Usage: python3 main.py [<output-dir>]
  - the output directory defaults to $MAKEFUN_OUTPUT_DIR, then /output.
  - the file written is <output-dir>/entry.png, mode 0644.
"""
import os
import shutil
import struct
import sys

SIG = b"\x89PNG\r\n\x1a\n"
CAP = 1_048_576
SIDE = 1024

BASE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(BASE, "entry.png")


def resolve_out():
    if len(sys.argv) > 1:
        return sys.argv[1]
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def check_png(path):
    """Return an error string when path is not a whole 1024x1024 PNG.

    Reads the 8-byte signature, the IHDR chunk and the trailing IEND chunk
    with stdlib struct only, so this runs in the grader sandbox too.
    """
    try:
        with open(path, "rb") as f:
            head = f.read(33)
            f.seek(0, os.SEEK_END)
            size = f.tell()
            f.seek(max(0, size - 12), os.SEEK_SET)
            tail = f.read(12)
    except OSError as exc:
        return f"cannot read {path}: {exc}"
    if len(head) < 33 or head[:8] != SIG:
        return f"{path}: not a PNG file (bad signature)"
    length, kind = struct.unpack(">I4s", head[8:16])
    if kind != b"IHDR" or length != 13:
        return f"{path}: first chunk is not IHDR"
    w, h = struct.unpack(">II", head[16:24])
    if (w, h) != (SIDE, SIDE):
        return f"{path}: dimensions {w}x{h}, expected 1024x1024"
    if tail != b"\x00\x00\x00\x00IEND\xaeB`\x82":
        return f"{path}: truncated PNG (no IEND trailer)"
    return None


def main():
    out_dir = resolve_out()
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    if not os.path.isfile(SRC):
        print(f"error: bundled image not found: {SRC}", file=sys.stderr)
        return 1
    err = check_png(SRC)
    if err:
        print(f"error: {err}", file=sys.stderr)
        return 1
    if os.path.getsize(SRC) > CAP:
        print(f"error: bundled entry.png is over the 1 MiB cap", file=sys.stderr)
        return 1
    # Copy through an explicit fd so the mode is 0644 whatever the umask is.
    with open(SRC, "rb") as src:
        fd = os.open(dst, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
        try:
            os.fchmod(fd, 0o644)
            with os.fdopen(fd, "wb", closefd=False) as out:
                shutil.copyfileobj(src, out)
        finally:
            os.close(fd)
    size = os.path.getsize(dst)
    if size > CAP:
        print(f"error: entry.png is {size} bytes, over the 1 MiB cap",
              file=sys.stderr)
        return 1
    err = check_png(dst)
    if err:
        print(f"error: {err}", file=sys.stderr)
        return 1
    print(f"wrote {dst} ({size} bytes, 1024x1024 PNG)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
