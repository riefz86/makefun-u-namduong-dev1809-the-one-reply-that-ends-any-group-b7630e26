import os

TEXT = (
    "New rule: whoever types next has to host Thanksgiving, "
    "do the dishes, and explain crypto to Grandma."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
