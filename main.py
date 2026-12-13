#!/usr/bin/env python3
"""Entry for make.fun's "Your Fridge Light Saw Everything at 3 A.M.".

Writes one line spoken by the fridge light to entry.txt inside
$MAKEFUN_OUTPUT_DIR (default /output). The gate wants UTF-8 text of
1-160 characters; the brief wants the leftover named, the excuse made
in the moment, who gets blamed at breakfast, and a turn in the last
clause.
"""

import os
import sys

LINE = (
    "3:07 a.m.: he ate his sister's labeled lasagna standing up, "
    "whispered 'just evening it out,' and at breakfast blamed the "
    "dog — who was at the vet."
)

MAX_CHARS = 160


def validate(text: str) -> None:
    if not text or text != text.strip():
        raise ValueError("line must be non-empty with no surrounding space")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"line is {len(text)} chars, gate allows {MAX_CHARS}")
    if "http" in text or "www." in text:
        raise ValueError("line must not contain links")
    if "lasagna" not in text or "breakfast" not in text:
        raise ValueError("brief wants the leftover and the breakfast blame")


def main() -> int:
    validate(LINE)
    # The light saw it; the dog has an alibi and a vet bill.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    with open(out_path, encoding="utf-8") as fh:
        written = fh.read()
    validate(written)
    if written != LINE:
        raise ValueError("read-back does not match the line")
    print(f"entry.txt ready: {len(written)} chars -> {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
