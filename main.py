"""Write the toaster's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "You jammed a frozen waffle in sideways and held my lever "
    "to 'help', so one corner burned black and the rest stayed "
    "frozen: a portrait of your geometry."
)


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
