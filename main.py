#!/usr/bin/env python3
"""Last Slice, One Line - a make.fun entry.

Writes one line, in the voice of the last slice of pizza left in the box
that nobody took, to entry.txt in the output directory.

The output directory is $MAKEFUN_OUTPUT_DIR when set, otherwise /output.
The line is written exactly, with no trailing newline, so the file holds
one line of 1-140 characters.
"""

import os

LINE = "The fridge light has come on four times tonight and nobody's opened the lid - I'm starting to think I'm not dinner, I'm a museum exhibit."


def main() -> None:
    if len(LINE) > 140:
        raise ValueError(
            f"line is {len(LINE)} characters, over the 140-character cap"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
