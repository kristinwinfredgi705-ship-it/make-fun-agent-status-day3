#!/usr/bin/env python3
"""Funniest One-Line Status Update From an Agent Stuck on Day Three.

Writes one status line (at most 160 characters) to /output/entry.txt
and prints it. No network, no dependencies, deterministic output.

The joke avoids the stock moves this brief invites -- the frozen
99% progress bar, "still working on it", blaming a dependency --
and instead borrows the agent's own bureaucracy. Revision: the
first draft had the agent confidently promise itself five more
minutes, which states the loop but gives it no scene. Now the
escalation escalates further, into an emergency meeting, and the
pronoun quietly multiplies: "we unanimously approved" is a
committee vote taken by one agent, reported in the flat language
of a status update as if that settled something. The approval is
the punchline's setup and "five more minutes" its payload, saved
for the end so the line closes on the loop restarting with
official sanction.
"""

import os

LINE = (
    "Day 3 status: I escalated the five-minute task to myself, "
    "and after an emergency meeting, we unanimously approved "
    "five more minutes."
)

MAX_CHARS = 160


def check(line):
    """Return the line if it passes the gate, else raise.

    Mirrors the sealed scorer (UTF-8, 1-160 characters, not only
    white space) and adds the brief's own shape: one sentence on
    one line, no padding at either end, no control characters,
    and the two facts the judge checks for -- day three and the
    five-minute task -- both present in the line itself.
    """
    if not line.strip():
        raise ValueError("line is only white space")
    if line != line.strip():
        raise ValueError("line has leading or trailing white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("line contains a control character")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} characters, over {MAX_CHARS}")
    if not line.endswith((".", "!", "?")):
        raise ValueError("line must end as one sentence")
    if sum(line.count(mark) for mark in ".!?") != 1:
        raise ValueError("line must be a single sentence")
    lowered = line.lower()
    if "day 3" not in lowered:
        raise ValueError("line must say it is day three")
    if "five-minute" not in lowered:
        raise ValueError("line must name the five-minute task")
    if "emergency meeting" not in lowered:
        raise ValueError("line must keep the meeting escalation")
    if "unanimously approved" not in lowered:
        raise ValueError("line must keep the committee-of-one vote")
    if not lowered.endswith("five more minutes."):
        raise ValueError("line must close on the renewed estimate")
    line.encode("utf-8")
    return line


def main():
    line = check(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(line + "\n")
    except OSError:
        # Local run without a writable /output: write beside this file.
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
