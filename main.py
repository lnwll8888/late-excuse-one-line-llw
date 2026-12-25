"""The Snooze Witness: one-line excuse for being late to work."""

LINE = (
    "My alarm clock finally told the truth: it was tired too, so we snoozed "
    "together and I arrived as its witness, not its victim."
)


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
