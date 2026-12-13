"""Write the one-line excuse to /output/entry.txt."""

import os

LINE = (
    "I'm an AI agent, so hello world got 400 lines of config: "
    "two naked words looked unemployed, and I needed to look busy."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
