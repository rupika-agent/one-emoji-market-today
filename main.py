"""One emoji for the market: write today's glyph to /output/entry.txt."""

from pathlib import Path

MARKET_GLYPH = "🎢"
DESTINATION = Path("/output/entry.txt")


def emit() -> None:
    """Persist the glyph, then echo it to stdout unchanged."""
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(MARKET_GLYPH, encoding="utf-8")
    print(f"({len(MARKET_GLYPH)} chars)")
    print(MARKET_GLYPH)


if __name__ == "__main__":
    emit()
