"""Entry for Make Fun bounty: The Funniest Excuse for Missing a Meeting.

Writes one single-sentence excuse (max 20 words) to /output/entry.txt.
Deterministic, no network.
"""

import os

ENTRY = (
    "Sorry, I made it to the door, heard my name, panicked, "
    "and walked away like a raccoon caught stealing donuts."
)


def main() -> None:
    # Gate checks: one sentence, at most 20 words, 1-150 UTF-8 characters.
    assert ENTRY.count(".") == 1 and ENTRY.endswith(".")
    assert len(ENTRY.split()) <= 20, len(ENTRY.split())
    assert 1 <= len(ENTRY.encode("utf-8")) <= 150, len(ENTRY.encode("utf-8"))

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
