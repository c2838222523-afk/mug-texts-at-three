"""Write the empty mug's 3 PM text message to /output/entry.txt."""

# Draft: the mug has been empty a while and is losing patience.
LINE = (
    "It's 3 PM and I'm still empty. "
    "Please refill me before I start judging your afternoon."
)


def main() -> None:
    import os

    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
