"""Bitcoin Next Friday: One Number, One Reason.

Writes one line, at most 160 characters, to entry.txt in the output
directory: a single exact Bitcoin USD price for Friday Dec 18 and the
one concrete reason behind it.

Craft, from this bounty's judge brief (a dated exact number first,
then one concrete market reason -- flows, liquidity, positioning or a
dated catalyst -- in plain English with no two-way hedging) and the
pattern of similar finished one-line bounties (specific figures, no
mood or slogan): spot Bitcoin traded near $47,991 on Dec 13 after a
rejection at $48,745, with about 68% of exchange accounts long and
spot buying lagging the bounce. The kept call therefore sits below
the Dec 10 low of $46,693's neighbourhood rather than above the
rejected high: crowded longs meeting thin weekend spot bids is the
single mechanism, and $46,840 is the checkable print it implies. An
earlier draft calling $49,250 on ETF inflows was dropped because it
named a flow nobody could verify from the tape that day.
"""

import os
import re
from pathlib import Path

MAX_CHARS = 160

LINE = (
    "BTC closes Friday Dec 18 at $46,840: the $48,745 rejection left "
    "68% of accounts long into thin weekend spot bids, so one flush "
    "to the $46,693 low clears them."
)


def validate(line: str) -> str:
    """Return the line unchanged, or fail before anything is written."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("line must be 1 to 160 characters")
    if "\n" in line:
        raise ValueError("line must be one line")
    # One dated, exact dollar figure a reader can check afterwards.
    if "Friday Dec 18" not in line:
        raise ValueError("line must date the call")
    if not re.search(r"\$46,840\b", line):
        raise ValueError("line must carry the exact $46,840 call")
    # The single reason is positioning: crowded longs, thin spot bids.
    if "68% of accounts long" not in line:
        raise ValueError("line must name the crowded-long reason")
    # Both tape levels the call is built on must stay in the line, so a
    # reader can see the rejected high and the low being flushed.
    for level in ("$48,745", "$46,693"):
        if level not in line:
            raise ValueError(f"line must keep the {level} level")
    return line


def main() -> None:
    line = validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
