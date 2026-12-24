"""Write the empty mug's 3 PM text message to /output/entry.txt.

Chen's idea: a short love letter from the mug, signed Yours, Mug.
Empty without you, literally, and the mug cannot fix that itself.
"""
import os

LINE = "Dear you: I'm empty without you. I cannot fix that. It's 3. Yours, Mug."


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} characters, cap is 160"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
