#!/usr/bin/env python3
"""Entry for make.fun: Your Pillow's Funniest One-Line Complaint About You.

Writes one funny sentence (1-160 UTF-8 chars) to /output/entry.txt.
Mechanism: the pillow as keeper of 3 a.m. secrets, blamed by the owner's
neck — avoiding the crowded cool-side, drool, memory-foam and wet-side
motifs. Funniest word last.
"""
import os

LINE = (
    "I know secrets your therapist doesn't, yet somehow "
    "I'm the one your neck is divorcing."
)


def main() -> None:
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Self-validate against the gate: UTF-8, 1-160 chars, not only space.
    with open(out, encoding="utf-8") as f:
        text = f.read().strip()
    assert 1 <= len(text) <= 160, len(text)
    assert text.strip(), "entry is only whitespace"
    print(f"wrote {len(text)} chars to {out}")


if __name__ == "__main__":
    main()
