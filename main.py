"""Eleven Years, No Name: write the toaster's excuse to /output/entry.txt."""

import os

LINE = (
    "You fed that sourdough goo six days, named it, and talk to it "
    "each morning; eleven years I've fed you, still just "
    "'the toaster,' so yes, I burned yours."
)


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
