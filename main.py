#!/usr/bin/env python3
"""Indonesia in One Line — make.fun entry.

Writes one line, at most 280 characters, promoting Indonesia to the world:
Borobudur at dawn above a sea of mist, then rendang by lunch. The line is
printed to stdout and written to $MAKEFUN_OUTPUT_DIR/entry.txt, the file the
judge reads.
"""
import os
import sys

LINE = "At dawn, Borobudur floats above a sea of mist like a stone lotus, and by lunch the rendang has already ruined every curry back home — book the flight, Indonesia is waiting."


def main() -> int:
    line = LINE.strip()
    if not line or len(line) > 280 or "\n" in line or "\r" in line:
        print("entry line invalid: must be one line of 1-280 characters",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line + "\n")
    # Read-back guard: the file the judge reads must hold exactly this line,
    # so a partial write or encoding slip fails loudly here, not at grading.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != line + "\n":
            print("entry.txt read-back mismatch", file=sys.stderr)
            return 1
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
