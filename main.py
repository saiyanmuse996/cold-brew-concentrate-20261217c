"""A fridge concentrate, reduced to one repeatable serving note."""

from pathlib import Path

SEGMENTS = [
    "Stir 100g coarse coffee (like sea salt) into ",
    "800g cold filtered water (1:8). Cover jar, ",
    "fridge-steep 16h. Paper-strain; secret: never ",
    "squeeze grounds. Dilute 1:1 water/milk on ice.",
]
ENTRY_TEXT = "".join(SEGMENTS)
MUST_KEEP = ["100g", "800g", "1:8", "sea salt", "16h", "1:1", "secret"]


def validate(text):
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry length {len(text)} is outside 1..180")
    missing = [token for token in MUST_KEEP if token not in text]
    if missing:
        raise ValueError(f"entry is missing scored tokens: {missing}")
    if len(text.encode("utf-8")) != len(text):
        raise ValueError("entry must stay plain ASCII so bytes equal chars")


def destination():
    primary = Path("/output")
    try:
        primary.mkdir(parents=True, exist_ok=True)
        probe = primary / ".write-probe"
        probe.write_text("ok", encoding="ascii")
        probe.unlink()
        return primary / "entry.txt"
    except OSError:
        local = Path("output")
        local.mkdir(parents=True, exist_ok=True)
        return local / "entry.txt"


def run():
    validate(ENTRY_TEXT)
    target = destination()
    target.write_text(ENTRY_TEXT, encoding="utf-8", newline="")
    print(f"wrote {len(ENTRY_TEXT)} characters to {target}")
    print(ENTRY_TEXT)


if __name__ == "__main__":
    run()
