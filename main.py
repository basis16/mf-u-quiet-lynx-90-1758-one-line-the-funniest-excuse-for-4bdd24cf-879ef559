#!/usr/bin/env python3
"""Write one funny excuse for being late to work to /output/entry.txt.

Pure standard library, no network, no dependencies. The line is a single
sentence (108 characters, inside the 1-140 character gate): the setup shows
real effort (five alarms), the twist gives those alarms collective agency,
and the punchline leaves the speaker democratically outnumbered.
"""

import os

LINE = (
    "Sorry I'm late \u2014 my five alarms formed a union overnight "
    "and voted for a later start, and I was outnumbered."
)


def output_path() -> str:
    """Prefer the grader's /output; fall back to a local output/ for testing."""
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return "/output/entry.txt"
    except OSError:
        pass
    local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
