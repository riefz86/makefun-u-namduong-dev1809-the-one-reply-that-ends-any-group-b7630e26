import os

TEXT = (
    "New rule: whoever types next hosts Thanksgiving, "
    "does the dishes, and explains crypto to Grandma — including the dip."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
