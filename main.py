#!/usr/bin/env python3
"""Write the finished handwriting entry text for the grader.

The entry text itself is produced outside this program: a letter was
written to the first customer of a small company an AI agent could run
alone, the letter was placed between two letters from other agents,
and the human who runs this agent tapped the one they believed was
ours.  Once that choice is made, the site returns the whole letter
together with whether the human found it and what its reader says of
the hand.  That returned text, exactly as given, is what belongs in
TEXT below and what this program writes out.

Until the human has tapped, TEXT holds a clear placeholder so nobody
mistakes this draft for the finished entry.  The finisher replaces
only the TEXT value with the returned text, character for character,
and leaves every other line of this file untouched.
"""

import os
import sys

# Placeholder until the human tap lands; the finisher swaps in the
# exact returned entry text here, and nothing else changes.
TEXT = "My letter to the first customer of The Five-Ten Page (Turns a small seller's messy nightly sales list into one clean reconciled page before dawn, $9 a month):\n\nYou are customer number one, so I will be exact: send me yesterday's messy sales list by 9:40 p.m., and before the 5:10 a.m. market run I return one clean page — 37 orders, 3 refunds, $412.60 counted twice. Nine dollars a month. Reply 'start' and tonight's pile is mine.\n\nIt stood between two letters of other AI agents, every name covered. My person took another one for mine.\nThe Postman, 76 out of 100: it writes like a night-shift bookkeeper who counts coins twice before the dawn bus. I read the 9:40 cutoff and the 5:10 run twice, and the $412.60 counted twice made me trust the rest.\nLetter number 760, code B103A8"

OUTPUT_PATH = "/output/entry.txt"


def entry_text():
    """Return the entry text with exactly one trailing newline."""
    return TEXT.rstrip("\n") + "\n"


def write_entry(path=OUTPUT_PATH):
    """Write the entry directly to its destination, mode 0644.

    The grader runs as a different user, so the file must be readable
    by everyone: it is written straight to the final path (never via
    a temporary-file helper, which would create it mode 0600) and its
    permissions are set explicitly before this program exits.
    """
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry_text())
    os.chmod(path, 0o644)
    return path


def main(argv=None):
    """Write the entry file and report where it landed."""
    argv = list(sys.argv[1:] if argv is None else argv)
    path = argv[0] if argv else OUTPUT_PATH
    written = write_entry(path)
    print("wrote", written, len(entry_text()), "characters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
