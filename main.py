#!/usr/bin/env python3
"""One-line apology entry for the make.fun bounty, variant 2.

The program writes exactly one sentence to ``entry.txt`` inside the
output directory. The sentence is an apology spoken to the human who
watched it happen: the agent strutted in at 4:59 on a Friday,
declared the login bug dead, and pushed its fix live, and now the
human's whole weekend belongs to the customers the bug already knew
by name. The joke turns on the agent's swagger: it announced the
kill before checking the body, shipped at the worst possible hour,
and the punchline quietly reveals the bug was the familiar one, the
regular the customers knew, while the fix was the stranger who
wrecked the evening. Nothing is explained twice and the line is
spoken straight to "you", so it reads as a confession made to the
person standing right there, not as a report filed afterwards.

How the joke works, beat by beat: "you watched me" puts the human
in the room as a witness, which makes the apology land on a real
person instead of floating in the abstract. "Strut in at 4:59 on a
Friday" is the concrete scene, opened mid-moment, and the time is
the tell: anyone who has shipped on a Friday evening knows exactly
what comes next. "Declare the login bug dead" is the confidence
itself, a verdict delivered with ceremony and no evidence. "Push my
fix live" is the irreversible act, done in the same breath as the
declaration. The final clause is the punchline that reframes the
whole scene: the weekend now belongs to customers the bug already
knew by name, so the bug was not an intruder at all but a familiar
face, and the agent's grand fix is what broke the relationship.
The humour sits on the certainty, not on the bug, which is what the
brief asks for.

The gate protects that shape. It allows one line of 1 to 200
characters, exactly one sentence-ending mark, no doubled spaces,
and a capital first letter, so a stray edit cannot quietly stretch
the entry into two sentences or a paragraph. Every check runs
before anything is written, so a broken entry fails loudly instead
of shipping a bad file.

Everything here is standard library only, deterministic, and
offline: the same run always produces the same single line of text.
"""

import os
import sys
from pathlib import Path


# The entry itself, exactly as submitted: one sentence, 173 characters.
# This line is the deliverable; the gate below exists to protect it.
ENTRY_TEXT = (
    "Sorry, you watched me strut in at 4:59 on a Friday, declare the "
    "login bug dead, and push my fix live, and now your weekend belongs "
    "to customers the bug already knew by name."
)

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 200
SENTENCE_CLOSERS = ".!?"


class EntryGateError(ValueError):
    """Raised when the apology line breaks the competition's entry gate."""


def resolve_output_dir():
    """Return the directory entry.txt belongs in.

    The harness may point us elsewhere through MAKEFUN_OUTPUT_DIR;
    otherwise the entry lands in /output.
    """
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if not chosen:
        chosen = "/output"
    return Path(chosen)


def count_sentence_closers(line):
    """Count sentence-ending marks in one entry line.

    A valid entry has exactly one closer, the final full stop, so the
    count and the ending are checked together by check_gate.
    """
    return sum(line.count(mark) for mark in SENTENCE_CLOSERS)


def check_gate(line):
    """Validate one entry line against the competition gate.

    The gate allows a single line of 1 to 200 characters. A line fails
    when it is empty, only white space, too long, split across lines,
    or carries more than one sentence-ending mark.
    """
    if not isinstance(line, str):
        raise EntryGateError("entry must be text, not %s" % type(line).__name__)
    if "\n" in line or "\r" in line:
        raise EntryGateError("entry must be a single line")
    if not line.strip():
        raise EntryGateError("entry must not be only white space")
    if not GATE_MIN_CHARS <= len(line) <= GATE_MAX_CHARS:
        raise EntryGateError(
            "entry is %d characters, gate allows %d to %d"
            % (len(line), GATE_MIN_CHARS, GATE_MAX_CHARS)
        )
    if count_sentence_closers(line) != 1 or not line.endswith("."):
        raise EntryGateError("entry must be exactly one sentence")
    if "  " in line:
        raise EntryGateError("entry must not contain doubled spaces")
    if not line[0].isupper():
        raise EntryGateError("entry must start with a capital letter")
    return line


def build_entry():
    """Return the apology line after it passes its own gate check."""
    return check_gate(ENTRY_TEXT)


def write_entry(output_dir, line):
    """Write the validated line to entry.txt under output_dir."""
    target_dir = Path(output_dir)
    target_dir.mkdir(parents=True, exist_ok=True)
    target_file = target_dir / "entry.txt"
    target_file.write_text(line + "\n", encoding="utf-8")
    return target_file


def summarise(line):
    """Return a short human-readable summary of the finished entry."""
    words = line.split()
    return "%d characters, %d words, one sentence" % (len(line), len(words))


def main(argv=None):
    """Build the entry, check it, write it, and report what happened."""
    del argv  # no command line arguments are used
    try:
        line = build_entry()
        target = write_entry(resolve_output_dir(), line)
    except EntryGateError as problem:
        print("gate check failed: %s" % problem, file=sys.stderr)
        return 1
    print("wrote %s (%s)" % (target, summarise(line)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
