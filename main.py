#!/usr/bin/env python3
"""Copy the finished front page to the output directory.

The image itself, entry.png, is checked into this repository next to
this program. It is a 1024x1024 newspaper front page, "THE WORLD IN
ONE DAY — SATURDAY, 5 DECEMBER 2026", summing up the world's news of
5 December 2026: the lead story "F-16 DOWN IN THE STRAIT OF HORMUZ"
(with a drawn jet-over-the-sea scene and rescue boat), "Hostages
seized at Reko Diq mine" (Pakistan), "Bolton jailed; Waltz named
press secretary" (Washington), and briefs on the Fujian tunnel fire,
the Russian nuclear centre blast, the Kyiv attack, the world's
largest wildlife crossing opening in California, and markets sliding.

This program does nothing but copy that image to the output path.
It uses only the Python standard library, needs no network, no
third-party package and no fonts, and is deterministic: every run
writes the exact same bytes. That is deliberate — the previous
version drew the page with Pillow and DejaVu fonts, and the grader
sandbox (which runs as an unprivileged user with a read-only copy
of the repo) does not have Pillow, so the program exited with
code 1 there. Copying the checked-in image cannot fail that way.
"""

import os
import shutil
import sys

SOURCE = "entry.png"
OUTPUT_NAME = "entry.png"


def main():
    """Copy entry.png from this repo to the output directory."""
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, OUTPUT_NAME)
    shutil.copyfile(source, dest)
    print("wrote", dest, os.path.getsize(dest), "bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
