#!/usr/bin/env python3
"""Roast a Degen Portfolio: print the sharpest one-sentence roast.

Reads the roast from roast.txt next to this file and prints it, one
sentence and nothing else. Deterministic: no randomness, no network,
no writes -- stdout only.
"""

import argparse
import os
import sys


def load_lines(path: str) -> list:
    with open(path, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Print the sharpest one-sentence roast of a degen portfolio."
    )
    parser.add_argument(
        "file", nargs="?", default=None,
        help="roast file to read (default: roast.txt next to this script)",
    )
    parser.add_argument(
        "--line", type=int, default=1,
        help="which non-empty line to print, 1-based (default: 1)",
    )
    args = parser.parse_args(argv)
    here = os.path.dirname(os.path.abspath(__file__))
    path = args.file or os.path.join(here, "roast.txt")
    lines = load_lines(path)
    if not lines:
        print("roast file is empty: %s" % path, file=sys.stderr)
        return 1
    if args.line < 1 or args.line > len(lines):
        print("no line %d in %s" % (args.line, path), file=sys.stderr)
        return 1
    print(lines[args.line - 1])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
