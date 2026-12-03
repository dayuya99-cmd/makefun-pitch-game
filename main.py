from pathlib import Path

ENTRY_LINE = (
    "Sail a blank ocean where your wake draws the map; sketch shapes to "
    "summon winds, reveal ports, or call monsters to fight."
)
OUTPUT_PATH = Path("/output/entry.txt")


def validate_pitch(text: str) -> str:
    cleaned = text.strip()
    if cleaned != text:
        raise ValueError("pitch must not carry surrounding whitespace")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"pitch length {len(text)} is outside 1-140")
    if "\n" in text or "\r" in text:
        raise ValueError("pitch must stay on a single line")
    return text


def summarize_pitch(text: str) -> str:
    words = text.replace(";", " ").replace(",", " ").split()
    return f"{len(text)} characters across {len(words)} words"


def main() -> None:
    pitch = validate_pitch(ENTRY_LINE)
    _summary = summarize_pitch(pitch)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(pitch.encode("utf-8"))
    confirm_written_bytes(OUTPUT_PATH, pitch)


def confirm_written_bytes(path: Path, text: str) -> None:
    on_disk = path.read_bytes()
    wanted = text.encode("utf-8")
    if on_disk != wanted:
        raise RuntimeError("written bytes drifted from the pitch text")


if __name__ == "__main__":
    main()
