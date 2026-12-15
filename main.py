"""Technically True: The Late Excuse Open.

Writes one line to /output/entry.txt: a late excuse whose claim can
really be true. Gate: UTF-8 text, 1 to 180 characters, one line.

The line is the critique-pick from CANDIDATES.md (8 candidates): being
early is itself the cause of the lateness, so the literal truth and
the joke are the same fact, and it dodges traffic/alarm stock lines.
"""

import os

# Revision after local grade (101 chars, gate pass): "got here" is how a
# person actually says it at the door, shorter than "arrived", and keeps
# the paradox front and centre. Final line is 102 characters.
LINE = (
    "Sorry I'm late — I got here early, waited outside so I wouldn't "
    "look eager, and timed that part wrong."
)


def main() -> None:
    assert LINE.strip() == LINE and LINE, "line must be non-blank, unpadded"
    assert 1 <= len(LINE) <= 180, f"gate is 1-180 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "must stay a single line"
    assert LINE.encode("utf-8").decode("utf-8") == LINE, "must be clean UTF-8"
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(out, "w", encoding="utf-8") as f:
            f.write(LINE)
    print(out, len(LINE))


if __name__ == "__main__":
    main()
