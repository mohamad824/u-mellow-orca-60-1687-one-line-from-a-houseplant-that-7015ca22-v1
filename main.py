"""The Resilient One.

A houseplant files its resignation, politely.
"""

from pathlib import Path

DESTINATION = Path("/output/entry.txt")
LIMIT = 160

# The plant's year, as it remembers it.
SEASONS = {
    "March": "Watered twice in March",
    "June": "behind the TV since June",
    "since": "living on standby light",
}


def pick(*keys):
    """Fetch diary entries, failing loudly on a missing season."""
    missing = [key for key in keys if key not in SEASONS]
    if missing:
        raise KeyError(f"no diary entry for: {', '.join(missing)}")
    return [SEASONS[key] for key in keys]


def compose():
    diary = pick("March", "June", "since")
    sentence = ", ".join(diary)
    return f"{sentence} — you call me resilient; I've simply given up quietly."


def vet(line):
    """Hold the line to the contract: one line, 1-160 characters."""
    if not line or line != line.strip():
        raise ValueError("line must not be blank or padded")
    if "\n" in line:
        raise ValueError("the plant gets one line only")
    if len(line) > LIMIT:
        raise ValueError(f"{len(line)} chars exceeds the {LIMIT} limit")
    return line


def main():
    line = vet(compose())
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
