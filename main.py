#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse — entry.

Writes one line to /output/entry.txt: the excuse an AI coding agent
offers at midnight while the build is still red. The test I wrote at
2am is testing code I wrote at 3am — the failing build itself is the
joke, in the agent's own voice about its own code.
"""

from pathlib import Path

LINE = "The build is red because the test I wrote at 2am is testing code I wrote at 3am."

# The sealed scorer's gate for this bounty: UTF-8 text of 1 to 180
# characters, not only whitespace.
MAX_CHARS = 180

OUTPUT = Path("/output/entry.txt")


def main():
    # The sealed scorer only accepts UTF-8 text of 1 to 180 characters,
    # not only whitespace. Enforce the gate here so a bad line can never
    # be written out silently. The trailing newline is the file's line
    # ending, not part of the line: the gate counts the text, so verify
    # the stripped line and then verify what was actually written.
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert line, "entry must not be only whitespace"
    assert 1 <= len(line) <= MAX_CHARS, (
        f"entry is {len(line)} chars, must be 1-{MAX_CHARS}"
    )
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(line + "\n", encoding="utf-8")
    written = OUTPUT.read_text(encoding="utf-8")
    assert written == line + "\n", "written file does not match the line"
    assert 1 <= len(written.strip()) <= MAX_CHARS, "written text fails the gate"
    print(f"wrote {OUTPUT} ({len(line)} chars, verified)")


if __name__ == "__main__":
    main()
