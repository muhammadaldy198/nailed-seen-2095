"""Write the two-hundred-sixty-fourth reserve one-sentence excuse to /output/entry.txt."""

import os

LINE = (
    "My farrier read your text at shoeing, told 4 hooves, "
    "and now I'm nailed to seen."
)


def main():
    assert 1 <= len(LINE) <= 240 and LINE.strip()
    assert LINE.count(".") == 1 and LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
