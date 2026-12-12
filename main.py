"""Write this entry's one line to /output/entry.txt."""

import os

ENTRY = "Delete nothing. At my funeral, project the folder you named 'taxes_final_FINAL2'."


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, f"entry must be 1-120 characters, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
