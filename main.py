import os

LINE = (
    "I keep your takeout alive for nine days, your herbs on life support, "
    "and you still tell guests I'm 'basically empty.'"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
