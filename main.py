"""The Apology After the Wrong Fix.

A tiny make.fun entry that writes one apology for shipping the wrong
fix: the fixer strutted in at 4:59 on a Friday, declared the login bug
dead, pushed live, and handed your weekend to customers the bug
already knew by name.

Pure Python 3.13 standard library, deterministic, no network. The
entry text is checked against the competition gate before anything
is written to disk.
"""

import os
import sys
from pathlib import Path

ENTRY_TEXT = (
    "Sorry, you watched me strut in at 4:59 on a Friday, declare the "
    "login bug dead, and push my fix live, and now your weekend belongs "
    "to customers the bug already knew by name."
)

SENTENCE_CLOSERS = (".", "!", "?")


def gate_errors(text):
    """Return a list of gate violations for *text* (empty means it passes).

    The gate: 1 to 200 characters, a single line, exactly one
    sentence-ending mark, valid UTF-8, and not whitespace only.
    """
    errors = []
    if not isinstance(text, str):
        return ["entry is not text"]
    if not text.strip():
        errors.append("entry is whitespace only")
    if not 1 <= len(text) <= 200:
        errors.append("entry must be 1 to 200 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        errors.append("entry must be a single line")
    closers = sum(1 for ch in text if ch in SENTENCE_CLOSERS)
    if closers != 1:
        errors.append(
            "entry must have exactly one sentence closer, got %d" % closers
        )
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        errors.append("entry is not valid UTF-8")
    return errors


def output_dir():
    """Resolve the output directory from MAKEFUN_OUTPUT_DIR (/output default)."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_entry(directory, text=ENTRY_TEXT):
    """Self-check the gate, then write entry.txt into *directory*."""
    errors = gate_errors(text)
    if errors:
        raise ValueError("entry failed the gate: " + "; ".join(errors))
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    return target


def main(argv=None):
    """Write the apology entry and print a short summary."""
    directory = output_dir()
    errors = gate_errors(ENTRY_TEXT)
    if errors:
        print("gate failed: " + "; ".join(errors), file=sys.stderr)
        return 1
    target = write_entry(directory)
    words = len(ENTRY_TEXT.split())
    print(
        "wrote %s (%d characters, %d words, one sentence)"
        % (target, len(ENTRY_TEXT), words)
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
