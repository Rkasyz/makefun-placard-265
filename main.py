"""Placard from 3026 -- make.fun entry #265.

Writes one museum wall card (a single sentence) to /output/entry.txt.
Python 3.13 standard library only.
"""

import os

ENTRY = "Rice cooker, 2026: a lidded pot that steamed rice, clicked itself off, and then held it warm until the next meal, and the next, because the household never unplugged it."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry length {len(text)} outside 1-280 gate")
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    os.replace(tmp_path, OUTPUT_PATH)
    verify_output()


def verify_output() -> None:
    with open(OUTPUT_PATH, "rb") as handle:
        raw = handle.read()
    text = raw.decode("utf-8")
    if text != ENTRY:
        raise SystemExit("entry.txt does not match ENTRY literal")
    if text.endswith("\n"):
        raise SystemExit("entry.txt must not end with a newline")
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry.txt length {len(text)} outside 1-280 gate")


if __name__ == "__main__":
    main()
