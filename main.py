import os

TEXT = (
    "Leftovers' Prom: at 7:03 p.m., put Tuesday's rice in the good bowl, "
    "add a candle, and let it choose the playlist."
)


def main():
    assert 1 <= len(TEXT) <= 140
    assert "\n" not in TEXT and "  " not in TEXT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
