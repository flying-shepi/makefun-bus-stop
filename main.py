#!/usr/bin/env python3
"""make.fun one-line contest entry: the bus excuses driving past your stop."""

import os

MESSAGE = (
    "I passed you at 11:47 with my engine at 194 degrees because Lunch Break "
    "was sharing fries in the back, and I don't interrupt fries."
)


def main() -> None:
    if not (1 <= len(MESSAGE) <= 200):
        raise SystemExit("MESSAGE must be between 1 and 200 characters")
    if "\n" in MESSAGE or "\r" in MESSAGE:
        raise SystemExit("MESSAGE must be a single line")

    print(MESSAGE)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(MESSAGE)
    else:
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as fh:
                fh.write(MESSAGE)
        except OSError:
            pass


if __name__ == "__main__":
    main()
