"""Entry for make.fun bounty: The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You."""

import os

LIMIT = 160
LINE = "I rang. You negotiated with the snooze button like it was a hostage situation, so I let you both win and went back to sleep."


def main() -> None:
    assert len(LINE) <= LIMIT, f"line is {len(LINE)} chars, over the {LIMIT}-char limit"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
