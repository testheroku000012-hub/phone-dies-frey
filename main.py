"""Phone Dies at 1%: one-line joke entry.

Writes the gated joke line to /output/entry.txt and prints it.
Standard library only, deterministic, no network.
"""

import os

JOKE = (
    "At 1%, my phone ignored everything I tapped, then found enough "
    "power to warn me my storage was almost full."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(JOKE + "\n")
    print(JOKE)


if __name__ == "__main__":
    main()
