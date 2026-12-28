"""One-line entry: writes the line to /output/entry.txt."""

import os

OUTPUT = "/output/entry.txt"

LINE = "You write dates on leftovers like they're evidence, then act betrayed when the three-week-old rice starts testifying against you."


def main() -> None:
    assert LINE.strip() == LINE and "\n" not in LINE and len(LINE) <= 280
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    with open(OUTPUT, encoding="utf-8") as f:
        assert f.read() == LINE + "\n"


if __name__ == "__main__":
    main()
