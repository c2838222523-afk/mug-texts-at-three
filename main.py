"""Write the empty mug's 3 PM text message to /output/entry.txt.

Voice notes: the mug texts like a neglected partner. Specific
detail first (empty since the 2:40 "one more email"), then the
punchline threat involving the water bottle it replaced.
"""
import os

LINE = (
    "3 PM check-in: I've been empty since your 2:40 'one more email.' "
    "Refill me, or I tell the water bottle you've been cheating on it with me."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} characters, cap is 160"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
