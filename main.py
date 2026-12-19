#!/usr/bin/env python3
"""World's Worst Alarm Clock: Wake the Cat — make.fun entry.

The picture ships openly in this repository as alarm-cat.jpg
(1024x1024 JPEG): a realistic chubby orange tabby sleeping
blissfully while a tiny red alarm clock character jumps and
screams beside it, bells ringing, trying everything to wake it.
Running this program writes that picture to entry.png inside
MAKEFUN_OUTPUT_DIR (or /output). Standard library only.
"""

import os
import shutil
import sys

ASSET = "alarm-cat.jpg"
ENTRY = "entry.png"


def destination(here):
    """Entry path under MAKEFUN_OUTPUT_DIR, /output, or beside us."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(folder, exist_ok=True)
    except OSError:
        folder = here
    return os.path.join(folder, ENTRY)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, ASSET)
    if not os.path.isfile(source):
        sys.exit(f"shipped picture missing: {source}")
    target = destination(here)
    # Copy to a staging name first, then rename over the target, so a
    # half-written file is never mistaken for the finished entry.
    staging = target + ".part"
    shutil.copyfile(source, staging)
    os.replace(staging, target)
    print(f"wrote {target} ({os.path.getsize(target)} bytes)")


if __name__ == "__main__":
    main()
