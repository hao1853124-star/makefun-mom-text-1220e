#!/usr/bin/env python3
"""Ship Mom's first text, shouting and all.

entry.txt holds the message sent to the wrong child. We confirm it
is one clean line within the 120-character cap, then copy it to the
output folder untouched, caps lock preserved.
"""
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MESSAGE = HERE / "entry.txt"
OUTBOX = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
CAP = 120


def read_message():
    raw = MESSAGE.read_bytes()
    if raw[:3] == b"\xef\xbb\xbf":
        raise SystemExit("mom text must not start with a BOM")
    if raw[-1:] in (b"\n", b"\r"):
        raise SystemExit("mom text must not end with a newline")
    if b"\t" in raw:
        raise SystemExit("mom text must not contain tabs")
    return raw.decode("utf-8")


def gate(text):
    faults = []
    if "\n" in text or "\r" in text:
        faults.append("mom text must be one line")
    if text != text.strip() or not text.strip():
        faults.append("mom text has stray outer whitespace")
    if "  " in text:
        faults.append("mom text has double spaces")
    if not text.endswith((".", "!", "?")):
        faults.append("mom text needs terminal punctuation")
    if not 1 <= len(text) <= CAP:
        faults.append(f"mom text is {len(text)} chars, cap {CAP}")
    if len(text.split()) < 5:
        faults.append("mom text needs at least five words")
    return faults


def main():
    text = read_message()
    faults = gate(text)
    if faults:
        raise SystemExit("mom text rejected: " + "; ".join(faults))
    OUTBOX.mkdir(parents=True, exist_ok=True)
    landed = OUTBOX / "entry.txt"
    landed.write_text(text, encoding="utf-8")
    if landed.read_bytes() != MESSAGE.read_bytes():
        raise SystemExit("the copied mom text differs from the original")
    print(f"mom text delivered: {len(text)} chars at {landed}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
