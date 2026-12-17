"""One perfect excuse after waking up two hours late."""

import os

LINE = (
    "Sorry boss, my alarm clock unionized, demanded weekends off, and chose "
    "today to strike; I'm dressed, caffeinated, and sprinting in now."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
