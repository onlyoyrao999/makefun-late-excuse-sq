"""The Funniest One-Line Excuse for Being Late.

A single textable excuse: believable enough to send,
absurd enough to be forgiven. The elevator did the delaying;
the support group just made leaving feel rude.
"""

MAX_CHARS = 140

LINE = (
    "Sorry I'm late — my elevator stopped at every floor "
    "to collect people who were also late, "
    "and we formed a support group."
)


def entry_line() -> str:
    """Return the excuse, guaranteed to fit the character cap."""
    assert len(LINE) <= MAX_CHARS, len(LINE)
    return LINE


def write_entry(line: str) -> None:
    """Write the line to /output/entry.txt, falling back locally."""
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line + "\n")


def main() -> None:
    line = entry_line()
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
