#!/usr/bin/env python3
"""One Image Prompt That Always Works — make.fun entry.

Writes a two-line text (129 characters total) to /output/entry.txt:
line 1 is a reusable image-generation prompt that works for any subject;
line 2 names the one concrete visual detail the prompt forces.
"""

import os

TEXT = (
    "35mm snapshot of any subject, a chipped enamel mug always in frame, "
    "soft morning light, muted tones\n"
    "a chipped enamel mug in frame"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
