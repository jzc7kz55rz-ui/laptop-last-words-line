"""Record a dying laptop's final line."""

from pathlib import Path

EPITAPH = "Tell my charger I loved it; I died as I lived — overheating with 47 tabs open and one unsaved masterpiece."
LIMIT = 120


def checked_epitaph():
    text = EPITAPH.strip()
    if not 1 <= len(text) <= LIMIT:
        raise ValueError("epitaph must fit the gate")
    return text


def record():
    stone = Path("/output/entry.txt")
    try:
        stone.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        stone = Path("entry.txt")
    stone.write_text(checked_epitaph(), encoding="utf-8")


if __name__ == "__main__":
    record()
