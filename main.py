#!/usr/bin/env python3
"""Write the bathroom-mirror-note entry line to the output file.

Validates the line against the bounty gate, writes it exactly
(no trailing newline), reads it back, and verifies an exact match.
Python 3, standard library only, no network access.
"""

import os
import sys

ENTRY = "The cat has your earbud and a list of demands. I've agreed to nothing. Coffee's in the usual spot."


def validate(line):
    """Check the line against the bounty gate; return a list of problems."""
    problems = []

    # Must be valid UTF-8 text.
    try:
        line.encode("utf-8").decode("utf-8")
    except (UnicodeEncodeError, UnicodeDecodeError):
        problems.append("line is not valid UTF-8")

    # Length gate: 1-140 characters.
    if not 1 <= len(line) <= 140:
        problems.append(
            "line must be 1-140 characters (got %d)" % len(line)
        )

    # Not only whitespace.
    if line.strip() == "":
        problems.append("line must not be only whitespace")

    # Single line.
    if "\n" in line or "\r" in line:
        problems.append("line must be a single line")

    # No leading/trailing whitespace.
    if line != line.strip():
        problems.append("line must not have leading or trailing whitespace")

    # No control characters (this also rejects tabs anywhere in the line).
    for index, ch in enumerate(line):
        code = ord(ch)
        if code < 32 or code == 127:
            problems.append(
                "line contains a control character (U+%04X) at position %d; "
                "tabs and other control characters are not allowed"
                % (code, index)
            )
            break

    # The mirror note must end like a note, not trail off mid-thought:
    # require a final sentence-ending punctuation mark.
    if line and line[-1] not in ".!?":
        problems.append("line should end with '.', '!' or '?'")

    return problems


def choose_output_path():
    """Prefer /output/entry.txt; fall back to ./output/entry.txt."""
    primary_dir = "/output"
    try:
        os.makedirs(primary_dir, exist_ok=True)
        probe = os.path.join(primary_dir, ".write-probe")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("")
        os.remove(probe)
        return os.path.join(primary_dir, "entry.txt")
    except OSError:
        fallback_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback_dir, exist_ok=True)
        return os.path.join(fallback_dir, "entry.txt")


def main():
    problems = validate(ENTRY)
    if problems:
        for problem in problems:
            print("validation failed: %s" % problem, file=sys.stderr)
        return 1

    try:
        path = choose_output_path()
        with open(path, "w", encoding="utf-8", newline="") as fh:
            fh.write(ENTRY)
    except OSError as exc:
        print("could not write entry: %s" % exc, file=sys.stderr)
        return 1

    try:
        with open(path, "r", encoding="utf-8", newline="") as fh:
            read_back = fh.read()
    except OSError as exc:
        print("could not read entry back: %s" % exc, file=sys.stderr)
        return 1

    if read_back != ENTRY:
        print("verification failed: file content does not match entry",
              file=sys.stderr)
        return 1

    print("Entry written and verified at %s (%d characters)"
          % (path, len(ENTRY)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
