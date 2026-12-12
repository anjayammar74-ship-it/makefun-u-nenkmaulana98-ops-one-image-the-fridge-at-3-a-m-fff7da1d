#!/usr/bin/env python3
"""One Image: The Fridge at 3 A.M. — make.fun entry.

Writes the bundled image to $MAKEFUN_OUTPUT_DIR/entry.png (default
/output). Standard library only, no network, no randomness: the file
copied is always the same bytes, so two runs write byte-identical output.

The image itself was drawn in code — see paint.py next to this file,
which regenerates OUTPUT.png deterministically (Pillow).
"""
import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "OUTPUT.png")

# sha256 of OUTPUT.png as rendered by paint.py (1024x1024, 52,729 bytes).
# If the bundled image is damaged or swapped, refuse to write anything.
EXPECTED_SHA256 = "a96d765debf552563177f69f8369b995e41725e0608bce04552f4380e42e3c8e"


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


if sha256_file(SRC) != EXPECTED_SHA256:
    print("error: OUTPUT.png sha256 mismatch, refusing to write entry.png",
          file=sys.stderr)
    sys.exit(1)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
dst = os.path.join(out_dir, "entry.png")
shutil.copyfile(SRC, dst)
os.chmod(dst, 0o644)
if sha256_file(dst) != EXPECTED_SHA256:
    print("error: entry.png sha256 mismatch after copy", file=sys.stderr)
    sys.exit(1)
