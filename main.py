"""A phone at 3% handing in its resignation.

Remake entry, 23 Dec 2026. The original entry staged a
deathbed scene -- farewell to the charger, a confession about
2 a.m. texts, a screenshot as the will. This one changes the
whole frame: the phone is not dying, it is quitting. At 3%
it files its resignation effective immediately and keeps the
owner's 40,000 photos as severance, which is exactly the
hostage every phone owner recognises -- the pictures are
only ever on the device that is about to go dark.

The line is assembled from its three beats in delivery
order (the battery reading, the resignation, the severance
punchline last), validated as one line within the 140
character gate, and written to entry.txt.
"""

import os
import sys

LIMIT = 140

# Delivery order matters: the 3% reading sets the scene, the
# resignation reframes dying as quitting, and the severance
# punchline has to land last, so the beats are joined in
# this order and checked in this order.
BEATS = (
    "I'm at 3%, so consider this my resignation, ",
    "effective immediately",
    " \u2014 and I'm keeping your 40,000 photos as severance.",
)

LINE = "".join(BEATS)


def validate(text):
    if "\n" in text or "\r" in text:
        raise ValueError("one line only")
    if not 0 < len(text) <= LIMIT:
        raise ValueError(f"length {len(text)} outside 1..{LIMIT}")
    if text != text.strip():
        raise ValueError("no leading or trailing whitespace")
    position = -1
    for beat in BEATS:
        found = text.find(beat.strip(" \u2014"))
        if found < 0:
            raise ValueError(f"missing resignation beat: {beat!r}")
        if found < position:
            raise ValueError(f"resignation beat out of order: {beat!r}")
        position = found
    return text


def main():
    line = validate(LINE)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print(f"wrote {len(line)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
