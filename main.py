"""Write a one-line snooze excuse to /output/entry.txt."""

import os

LINE = (
    "Five more minutes, please — put it on tomorrow-me's tab; "
    "he has a job and everything."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
