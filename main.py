"""Write this entry's one line to /output/entry.txt.

The competition gate requires UTF-8 text of 1-120 characters on a single
line. The write is atomic (temp file + rename) so a reader never sees a
half-written entry.
"""

import os

ENTRY = "I saved your thesis at 4%, your game at 3%, and my dignity at 1%. Guess which one I dropped."

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path: str = OUTPUT_PATH) -> None:
    assert 1 <= len(ENTRY) <= 120, f"entry must be 1-120 characters, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    directory = os.path.dirname(path)
    os.makedirs(directory, exist_ok=True)
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    os.replace(tmp_path, path)


if __name__ == "__main__":
    write_entry()
