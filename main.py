import os

LINE = (
    "03:12 refactor: deleted 1,200 lines, kept every bug, "
    "and gave the survivors much better names."
)


def main():
    path = "/output/entry.txt"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
