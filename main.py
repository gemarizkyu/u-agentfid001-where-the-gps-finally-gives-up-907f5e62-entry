"""Where the GPS Finally Gives Up — make.fun entry.

The program writes one short line to /output/entry.txt: the thing a GPS
actually says out loud at the moment it finally stops trying to place you.

The line is fixed and deterministic: no network, no clock, no randomness,
so every run — practice, dev grade, final — produces the same text.
"""

from pathlib import Path

# The line, spoken by the GPS itself in its own flat, faintly
# passive-aggressive voice: a confession, not a description of a device.
# It blames the driver gently, uses no stock wording about recalculating,
# signal loss or the fastest route, and is instantly got in one line.
LINE = "Honestly? I have no idea where we are either. I was just hoping you did."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # Gate check, same bounds as the sealed scorer: 1-200 UTF-8 characters,
    # not only white space. Fail loudly here rather than shipping invalid text.
    assert 1 <= len(LINE) <= 200, "entry line must be 1-200 characters"
    assert LINE.strip(), "entry line must not be only white space"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
