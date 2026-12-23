"""One-line excuse from an elevator that stopped between floors.

The elevator speaks in the first person, in a deadpan machine voice:
it is not broken, it is on strike, because floor 13 keeps jamming its
doors with a pizza box. Everyone waits between floors until floor 13
apologizes -- the punchline lands in the back half of the line.
"""

import os

LINE = (
    "I am not broken, I am on strike: floor 13 keeps jamming my doors "
    "with a pizza box, so we all wait between floors until it apologizes."
)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 160:
        raise SystemExit("entry must be 1-160 characters")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    # One clean line, no trailing newline, so the file is byte-identical
    # on every run and stays inside the 1-160 character gate.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
