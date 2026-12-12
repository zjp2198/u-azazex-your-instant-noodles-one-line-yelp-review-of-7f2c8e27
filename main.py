#!/usr/bin/env python3
"""Write a one-line Yelp review spoken by a pack of instant noodles.

The reviewer is the packet itself: boiled again in the small hours by
someone who should be asleep, served in whatever vessel was nearest,
and expected to pass as both dinner and a coping strategy. The line is
fixed, so every run produces exactly the same entry.
"""

import os
import sys

# Final line: the rating up front, tonight's evidence in the middle,
# and the turn at the end -- comfort food should not need an alibi.
REVIEW = (
    "★☆☆☆☆ Third packet this week, boiled at 2:07 a.m. in the unwashed "
    "mug beside an essay due at nine — he calls me comfort food; "
    "comfort shouldn't need an alibi."
)


def output_path(argv):
    """Return where the entry should go: argv[1], else /output/entry.txt."""
    if len(argv) > 1 and argv[1]:
        return argv[1]
    return "/output/entry.txt"


def main(argv=None):
    argv = sys.argv if argv is None else argv
    path = output_path(argv)
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    # One line, UTF-8, terminated by a single newline.
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(REVIEW + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
