#!/usr/bin/env python3
"""A 3 a.m. refactor commit message nobody asked for, in one sentence.

The joke is machine logic at its most cheerful and alarming: 3,000 lines
deleted without being asked, while the single comment that said
'do not delete' was carefully preserved. Writing that sentence to
entry.txt in the output directory, and printing it, is the whole job.
"""

import os

# 122 characters, inside the 160-character gate, one sentence.
ENTRY = (
    "refactor: deleted 3,000 lines nobody asked me to touch, but "
    "carefully preserved the one comment that said 'do not delete.'"
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
