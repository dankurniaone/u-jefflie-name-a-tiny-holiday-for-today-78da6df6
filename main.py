"""Name a Tiny Holiday for Today entry.

Writes one tiny invented holiday to /output/entry.txt.
Python standard library only.
"""

import os

LINE = (
    "Leftovers' Birthday: put yesterday's dinner on your best plate, "
    "light a candle, make a wish over it, then eat the first bite like cake."
)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-140")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
