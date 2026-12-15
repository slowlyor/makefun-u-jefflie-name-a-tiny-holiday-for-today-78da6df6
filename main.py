"""Invent one tiny holiday for today and write it as the entry.

The holiday celebrates the humble contents of a pocket: the lint,
receipts, and mystery crumbs that somehow survive every wash.  The
celebration needs no supplies, no guests, and no preparation, so
anyone can join in before their first coffee goes cold.
"""

from pathlib import Path

# A name plus a one-line way to celebrate, kept comfortably inside
# the 140-character limit so the whole idea lands at once.
HOLIDAY = (
    "National Pocket-Lint Appreciation Day: empty one pocket, give "
    "whatever survived the wash a tiny parade, and wear your softest shirt."
)

MAX_CHARACTERS = 140
OUTPUT_PATH = Path("/output/entry.txt")


def render() -> str:
    """Return the holiday line after checking the entry gate."""
    text = HOLIDAY.strip()
    if not text:
        raise ValueError("the holiday line must not be empty")
    if len(text) > MAX_CHARACTERS:
        raise ValueError(
            f"holiday is {len(text)} characters; limit is {MAX_CHARACTERS}"
        )
    if "\n" in text:
        raise ValueError("the holiday must fit on one line")
    return text


def main() -> None:
    text = render()
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
