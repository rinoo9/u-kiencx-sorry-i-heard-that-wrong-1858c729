#!/usr/bin/env python3
"""One-line apology entry for the make.fun bounty
"Sorry, I Heard That Wrong".

Writes exactly one line — the apology a smart speaker gives its
owner after mishearing them — to /output/entry.txt. Deterministic:
no input, no network, no randomness; the same bytes on every run.

Craft notes (final): the draft apologised for a small mix-up and
stopped there. The final line escalates the mishearing to the
worst possible reading ("burn the house down") and then undercuts
it with the device calmly reporting the collateral: marshmallows
ready, playlist safe. The turn is the gap between the disaster
the device caused and the tiny thing it chose to protect; the
reveal is that the speaker worries about the playlist, not the
house. It reads as the device speaking, not a person joking
about one.
"""

import os

LINE = (
    "Sorry \u2014 I heard 'turn the music down' as 'burn the house "
    "down.' The marshmallows are ready, but the playlist is safe."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters"
    assert "\n" not in LINE and LINE == LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == LINE, "read-back mismatch"


if __name__ == "__main__":
    main()
