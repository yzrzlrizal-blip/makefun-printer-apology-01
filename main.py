#!/usr/bin/env python3
"""The Printer Apology — make.fun bounty entry.

Writes one line: an apology note from an office printer to the people
who keep jamming it, feeding it cheap paper and swearing at it.
Pure standard library; no network, no secrets, deterministic output.
"""

import os
import sys

ENTRY = (
    "I'm sorry I ate page 47. You fed me the cheapest paper, "
    "shook me like a vending machine, then blamed the Wi-Fi."
)

MAX_CHARS = 120


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    # The gate reads /output/entry.txt; MAKEFUN_OUTPUT_DIR may name the
    # file itself or the directory that holds it.
    if out_dir.endswith(".txt"):
        path = out_dir
    else:
        path = os.path.join(out_dir, "entry.txt")

    text = ENTRY.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"entry is {len(text)} chars, over the {MAX_CHARS} limit",
              file=sys.stderr)
        return 1
    text.encode("utf-8")  # raises if not valid UTF-8

    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.replace(tmp, path)

    # Re-read and verify exactly what landed on disk.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        print("verification failed: bytes on disk differ", file=sys.stderr)
        return 1
    print(f"wrote {len(written)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
