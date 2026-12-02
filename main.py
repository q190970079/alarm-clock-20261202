"""Write the alarm clock's excuse to /output/entry.txt."""

import os

ENTRY = "I rang at 7:00. You slapped snooze so hard I filed for workplace harassment."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
