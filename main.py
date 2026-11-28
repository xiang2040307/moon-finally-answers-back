"""The Moon Finally Answers Back entry: write one line to /output/entry.txt.

The Moon, at last, answers everyone who has ever stared up at it,
wished on it, howled at it and made it late-night promises.
Four billion years of moving the oceans, and still the howling
is about being left on read.
"""

import os

LINE = "Four billion years I've moved your oceans, and you still howl at me because he left you on read."

# Sealed gate: the entry must be 1-240 UTF-8 characters, not only whitespace.
if not (1 <= len(LINE) <= 240 and LINE.strip()):
    raise SystemExit(f"entry line invalid: {LINE!r} ({len(LINE)} chars)")


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # The grader collects /output as another user: leave the file world-readable.
    os.chmod("/output/entry.txt", 0o644)
    # Verify the mode landed as 0644 (chmod can silently fail on some filesystems).
    if oct(os.stat("/output/entry.txt").st_mode & 0o777) != "0o644":
        raise SystemExit("entry.txt mode is not 0644")
    # Read-back check: what landed on disk must be exactly the line,
    # and its UTF-8 byte length must match the gate (1-240 bytes here too).
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise SystemExit("entry.txt does not match LINE")
    if not 1 <= len(written.encode("utf-8")) <= 240:
        raise SystemExit("entry.txt byte length out of gate")


if __name__ == "__main__":
    main()
