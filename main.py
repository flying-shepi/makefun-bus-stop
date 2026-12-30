import os

MESSAGE = "I could've braked for you or saved that man's coffee, and unlike you, he'd already paid."


def main():
    if not (1 <= len(MESSAGE) <= 200):
        raise ValueError("MESSAGE must be between 1 and 200 characters")
    if "\n" in MESSAGE or "\r" in MESSAGE:
        raise ValueError("MESSAGE must be a single line without newlines")

    print(MESSAGE)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(MESSAGE)
    else:
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(MESSAGE)
        except OSError:
            pass


if __name__ == "__main__":
    main()
