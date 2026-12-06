"""Emit the Moon restaurant review: one grey menu, one crater table."""

import os
from pathlib import Path

ENTRY = "The Moon serves one grey tasting menu in a silent room with Earth in the window, and though the soup arrived cold and the waiter never came back, I would book the crater table again."

def main():
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    assert 1 <= len(ENTRY) <= 240 and ENTRY.count(".") == 1
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
