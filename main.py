"""Write the empty mug's 3 PM text message to /output/entry.txt."""

import os

TEXT = (
    "It's 3 PM. You've refilled your water bottle twice since lunch. "
    "I'm empty. Refill me too \u2014 I used to be your favorite."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
