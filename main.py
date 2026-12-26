"""Two Drops, One Tasting Menu: a polite note for the shared coffee pot."""

from pathlib import Path

OUT = Path("/output/entry.txt")

TEXT = (
    "Gentle note: our shared pot holds exactly 2 drops, so the 9:12 a.m. "
    "brew left a tasting menu, not coffee - kindly make the next pot. Thanks!"
)


MAX_CHARS = 180


def validate(text: str) -> str:
    """Gate guard: one polite line of 1-180 characters about 2 drops."""
    cleaned = " ".join(text.split())
    if not 1 <= len(cleaned) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(cleaned)}")
    if "\n" in cleaned or "2 drops" not in cleaned:
        raise ValueError("note must be one line mentioning the 2 drops")
    return cleaned


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(validate(TEXT) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
