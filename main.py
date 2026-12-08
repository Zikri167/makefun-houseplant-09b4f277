#!/usr/bin/env python3
"""Emit a one-line houseplant review for the make.fun entry."""

from pathlib import Path


def review_text() -> str:
    return "She rotates me every week so I grow evenly, then turns my best leaves to the wall so her photos look better."


def validate(text: str) -> None:
    if text != text.strip():
        raise ValueError("review text must not have surrounding whitespace")
    if len(text) == 0:
        raise ValueError("review text is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("review text must fit on one line")
    if len(text) > 199:
        raise ValueError("review text is longer than 199 characters")


def main() -> None:
    text = review_text()
    validate(text)
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary = destination.with_suffix(".tmp")
    temporary.write_text(text, encoding="utf-8")
    written = temporary.read_text(encoding="utf-8")
    if written != text:
        temporary.unlink(missing_ok=True)
        raise OSError("written entry did not match the validated text")
    temporary.replace(destination)


if __name__ == "__main__":
    main()
