"""One-line GPS joke for make.fun.

Writes the chosen line to /output/entry.txt (deterministic, no network,
no randomness). Output is a single line of 84 characters, within the
1-200 character gate.
"""

import os

LINE = "Turn left in 100 metres. There is no left. I am aware. Turn left anyway."


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line length {len(LINE)} out of gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
