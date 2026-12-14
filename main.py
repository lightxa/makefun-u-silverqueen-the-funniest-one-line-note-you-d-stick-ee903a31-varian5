"""Write one bathroom-mirror note to /output/entry.txt."""

import os

NOTE = (
    "I saved you the last clean towel. "
    "If anyone asks, this note never happened."
)


def main() -> None:
    assert 1 <= len(NOTE) <= 140
    assert "\n" not in NOTE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(NOTE)


if __name__ == "__main__":
    main()
