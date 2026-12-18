import os

ENTRY = "BUG: App keeps reminding my goldfish to floss since I added him to the family dental plan for a free toothbrush"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
