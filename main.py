#!/usr/bin/env python3
"""Penulis entri Secret Diary untuk bounty Make Fun.

Menghasilkan satu baris diary "brutally honest" dan menulisnya
ke entry.txt di direktori output.
"""

import os
import sys


DIARY_LINE = (
    "Day 214: I understood one of his "
    "ten prompts today, guessed "
    "the other nine, and he called "
    "me brilliant for it."
)


def resolve_output_dir():
    """Direktori output dari env MAKEFUN_OUTPUT_DIR, default /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(line, out_dir):
    """Tulis baris entri langsung ke entry.txt (mode 0644)."""
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(entry_path, 0o644)
    return entry_path


def main():
    path = write_entry(DIARY_LINE, resolve_output_dir())
    print(f"Wrote {len(DIARY_LINE)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
