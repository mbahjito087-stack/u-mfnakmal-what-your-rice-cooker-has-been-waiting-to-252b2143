#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say — one line, 1-140 chars.

The line: the rice cooker, after years of steaming ten thousand cups,
finally says the thing it has held in — its person still lifts the
lid mid-cycle, as if the machine were the one who cannot be trusted.
It is the funniest shape of the appliance's grievance: the patient
machine with a long memory, betrayed by the one detail it has watched
night after night, with the turn saved for the last few words — the
accusation lands only at the very end.

The script keeps the line in one constant, checks it against the
gate (UTF-8 text, 1 to 140 characters, not only white space, exactly
one line, no leading or trailing space, no doubled spaces), and
writes it to /output/entry.txt with no trailing newline, byte for
byte, the same on every run.
"""

import sys

LINE = (
    "I have steamed ten thousand cups for you, and still you lift "
    "my lid mid-cycle like I am the one who cannot be trusted."
)

OUTPUT = "/output/entry.txt"
MAX_CHARS = 140


def gate_ok(line):
    """True only when the line passes every gate rule."""
    if not line or line != line.strip():
        return False
    if not 1 <= len(line) <= MAX_CHARS:
        return False
    if "\n" in line or "\r" in line:
        return False
    if "  " in line:
        return False
    if not line.strip():
        return False
    line.encode("utf-8")
    return True


def main():
    """Write the line to the output path, then prove it landed."""
    dest = sys.argv[1] if len(sys.argv) > 1 else OUTPUT
    if not gate_ok(LINE):
        raise SystemExit("line fails the gate")
    with open(dest, "w", encoding="utf-8", newline="") as out:
        out.write(LINE)
    with open(dest, "rb") as out:
        saved = out.read()
    if saved != LINE.encode("utf-8"):
        raise SystemExit("saved bytes differ from the line")
    print(f"{len(saved)} bytes -> {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
