"""Self-incriminating bug line: write the one-line entry.

The subject line convicts its own reporter: the app reminds the
goldfish to floss only because the reporter added him to the family
dental plan, and the petty motive, a free toothbrush, lands last.
"""

import os

ENTRY = (
    "BUG: App keeps reminding my goldfish to floss since I added him "
    "to the family dental plan for a free toothbrush"
)


def main() -> None:
    # Gate: one subject line, 1-200 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 200 and ENTRY.strip() and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
