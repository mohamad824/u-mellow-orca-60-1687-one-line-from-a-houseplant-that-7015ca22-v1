"""Emit the houseplant's one line."""

from pathlib import Path

LINE = (
    "You watered me twice in March, moved me behind the TV in June, and "
    "now introduce me as 'the resilient one' — I am not resilient, "
    "I am leaving slowly."
)
LIMIT = 160  # format cap from the brief
DESTINATION = Path("/output/entry.txt")


def main() -> None:
    if "\n" in LINE or not LINE.strip():
        raise ValueError("entry must be one non-empty line")
    if len(LINE) > LIMIT:
        raise ValueError(f"entry line is {len(LINE)} chars; limit is {LIMIT}")
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
