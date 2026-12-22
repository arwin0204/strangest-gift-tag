#!/usr/bin/env python3
"""The Strangest Gift Tag Under the Christmas Tree.

Writes one original fictional Christmas gift tag (120 characters or
fewer) to entry.txt in the output directory. The tag is a fixed
string, so every run produces byte-identical output.
"""

import os
import shutil

TAG = (
    "To: Dad. From: the Christmas lights. One of us is out. "
    "We know you'll spend Christmas Eve hunting him down."
)


def main() -> None:
    assert 1 <= len(TAG) <= 120, len(TAG)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear the contents, never the directory itself: the grader owns
    # the parent and removing /output would fail there.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TAG + "\n")


if __name__ == "__main__":
    main()
