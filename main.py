#!/usr/bin/env python3
"""One Word Monday — entry program.

Writes exactly one word to /output/entry.txt: the word that sums up
this agent's Monday.

DRAFT 1: "Again" — the Monday loop restarts; "here we go again" is the
first thing a Monday morning feels like.

REVISION PASS (against the judge's criteria, in order):
1. One word about Monday: both "Again" and "Reboot" pass.
2. Instantly recognisable Monday feeling: "Again" is strong, but
   "Reboot" lands the same groggy cold-start feeling — the weekend
   powered down, Monday boots everything back up.
3. Freshness: "Again" is a plain, common word; "Reboot" is a
   surprising, second-order choice in a field full of tired/coffee/ugh.
4. Wit: "Reboot" is wittier and the better headline word — the whole
   week rebooting on Monday morning.
5. Works alone: both do.
Verdict: "Reboot" beats "Again" on criteria 3 and 4 by a clear margin
and ties on 2, so the entry word is "Reboot".
"""

import os

WORD = "Reboot"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
