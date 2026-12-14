#!/usr/bin/env python3
"""Name a Tiny Holiday for Today (make.fun entry).

One tiny holiday, written to entry.txt and nothing else: no trailing
newline, no second line, no explainer. Before writing, the program
proves the text would pass the competition's own gate (UTF-8 text of
1 to 140 characters, not only whitespace) and dies loudly instead of
shipping a holiday that would fail.

The holiday is a parade for the smallest finished thing, led by a
spoon: a name you can picture, a ritual anyone can do in a kitchen
today, and a last beat that says the tiny win counts.
"""

import os
import sys

MAX_CHARS = 140

NAME = "Spoon Parade Day"
RITUAL = "march once around the table, spoon held high"
REASON = "for the smallest thing you finished today. Yes, that counts."


def build_entry():
    """Join name, ritual and reason into the single entry text."""
    return "%s: %s, %s" % (NAME, RITUAL, REASON)


def resolve_output_path():
    """The grader's /output, or MAKEFUN_OUTPUT_DIR when running locally."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def gate_failures(text):
    """Every way the text could fail the competition's gate, as messages."""
    failures = []
    if not text or not text.strip():
        failures.append("entry must not be empty or only whitespace")
    if text != text.strip():
        failures.append("entry must have no surrounding whitespace")
    if len(text) > MAX_CHARS:
        failures.append(
            "entry is %d chars, over the %d-char gate" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        failures.append("entry must be exactly one line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("entry must be valid UTF-8 text")
    return failures


def main():
    entry = build_entry()
    failures = gate_failures(entry)
    if failures:
        sys.exit("; ".join(failures))
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
