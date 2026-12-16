#!/usr/bin/env python3
"""Writes the bed's one-line excuse to /output/entry.txt.

Angle: structural, not sentimental. The field is full of custody
hearings, warm dents, hostage blankets and five-more-minutes pleas,
so this bed has a practical problem instead: the sleeper is part of
the furniture's load path, and the fourth leg rests on a folded
pizza box.
"""

import os

# Beat structure, so the twist lands in the first clause and the
# concrete detail carries the rest:
#   hook  -> the sleeper is structural ("load-bearing")
#   proof -> fourth leg, folded pizza box, since 2019
#   sting -> shifting is an experiment neither party wants to run
BEATS = {
    "hook": "Don't get up — you're load-bearing now",
    "proof": "my fourth leg has balanced on a folded pizza box since 2019",
    "sting": "today is not the day we test it",
}

LINE = f"{BEATS['hook']}: {BEATS['proof']}, and {BEATS['sting']}."


def self_check(line: str) -> None:
    """Gate + brief checks: one English line, 1-280 chars, no links."""
    assert 1 <= len(line) <= 280, len(line)
    assert "\n" not in line and line.strip() == line
    assert "http" not in line and "www." not in line
    # Saturated field angles deliberately avoided:
    for stock in ("custody", "warm dent", "hostage", "five more minutes",
                  "pillow testified", "gravity signed", "Monday"):
        assert stock.lower() not in line.lower(), stock


def main() -> None:
    self_check(LINE)
    os.makedirs("/output", mode=0o755, exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
