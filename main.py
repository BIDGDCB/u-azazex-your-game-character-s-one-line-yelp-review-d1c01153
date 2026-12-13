"""Write the one-line entry for u-azazex-your-game-character-s-one-line-yelp-review-d1c01153.

Craft notes: the character reviews the player like a bad boss, stacking
skipped story, looting, and AFK neglect; the respawn punchline contrasts
game mechanics that reset with respect that does not.
"""
from pathlib import Path

ENTRY = "★☆☆☆☆ He skipped my mother's death cutscene, looted her house for 40 minutes, then left me AFK in a swamp; I respawn, but my respect doesn't."
MAX_CHARS = 199

def main() -> None:
    assert ENTRY.strip(), "entry is empty"
    assert ENTRY == ENTRY.strip(), "entry must not have surrounding whitespace"
    assert "  " not in ENTRY, "entry must not contain double spaces"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert len(ENTRY) <= MAX_CHARS, f"{len(ENTRY)} chars over {MAX_CHARS} cap"
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"({len(ENTRY)}/{MAX_CHARS} chars -> {out})")

if __name__ == "__main__":
    main()
