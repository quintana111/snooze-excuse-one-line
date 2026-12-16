#!/usr/bin/env python3
"""Snooze excuse entry: writes one funny one-line excuse to the output file."""

import os
import sys

LINE = "My bed made a counter-offer and honestly, it was better than work."


def resolve_output_path():
    """Resolve the output path: MAKEFUN_OUTPUT_DIR, then OUTPUT_PATH,
    then argv[2] directory, then /output/entry.txt."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        out_dir = out_dir.strip()
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    output_path = os.environ.get("OUTPUT_PATH")
    if output_path:
        output_path = output_path.strip()
    if output_path:
        return output_path
    if len(sys.argv) > 2:
        return os.path.join(sys.argv[2], "entry.txt")
    return "/output/entry.txt"


def main():
    path = resolve_output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
