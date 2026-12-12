"""Write this entry's one line to /output/entry.txt."""

import os

ENTRY = "I saved your thesis at 4%, your game at 3%, and my dignity at 1%. Guess which one I dropped."


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, f"entry must be 1-120 characters, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
