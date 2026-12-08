from pathlib import Path

ENTRY_TEXT = "Probation extended: you apologized to my brown tips three times, watered me once, and called moving me toward the window a growth strategy."


def validate_entry(text):
    if not text.strip():
        raise ValueError("entry text must not be blank")
    if len(text) > 199:
        raise ValueError("entry text exceeds the 199 character limit")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must stay on one line")
    return text


def prepare_output_path():
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir / "entry.txt"


def main():
    entry = validate_entry(ENTRY_TEXT)
    output_path = prepare_output_path()
    output_path.write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
