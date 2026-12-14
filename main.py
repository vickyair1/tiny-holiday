#!/usr/bin/env python3
"""Name a Tiny Holiday for Today — deterministic entry writer.

Writes the exact chosen holiday line (122 characters, within the
140-character limit) to /output/entry.txt as UTF-8 with no trailing newline.
"""

import os

ENTRY = (
    "Museum of One Mug Day: Set your oldest mug on a book, "
    "label it 'Still Holding Warmth,' and admire it for two full minutes."
)


def main() -> None:
    assert len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, over the 140 limit"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
