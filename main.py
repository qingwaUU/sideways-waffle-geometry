"""Write the toaster's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "For years you've stabbed my slots with a butter knife, still "
    "plugged in, to rescue stuck toast — today I burned it black "
    "before you could operate again."
)


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
