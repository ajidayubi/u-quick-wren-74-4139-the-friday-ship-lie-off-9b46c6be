#!/usr/bin/env python3
"""Write the Friday Ship Lie-Off entry line to /output/entry.txt.

The entry is a single line: the most convincing lie a developer tells
themselves right before shipping on a Friday. The output path is
absolute (/output/entry.txt) so the program works from any cwd.
No trailing newline: the file holds exactly the entry line.
"""
import os

ENTRY = "It's Friday and my laptop's at 3% \u2014 if I don't ship now, the fix dies with the battery."

def main():
    # Fail loudly instead of shipping an entry the gate would reject.
    if not 1 <= len(ENTRY) <= 140 or not ENTRY.strip():
        raise SystemExit("entry violates the 1-140 character gate")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
