import os

LINE = "You stare into me at midnight hoping the leftover rice turned into cake, then shut me like I failed you \u2014 I keep food cold, I don't do miracles or menu changes."

def main():
    for path in ("/output/entry.txt", "./entry.txt"):
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(LINE)
            break
        except OSError:
            continue
    print(LINE)

if __name__ == "__main__":
    main()
