#!/usr/bin/env python3
"""GridlockGremlin entry generator.

Writes a fixed App Store style description to the competition
output location, falling back to a file beside this script.
"""

import os

ENTRY = """GridlockGremlin turns your late commute into a boss-ready excuse in 10 seconds.
Pick the culprit — traffic, a stalled train, a dead alarm — choose Safe, Bold, or Swan-Level, and get one clean line.
• Cause-matched, never generic
• History log flags repeats before your boss does
• One-tap send before your coffee cools
Try: “My train stopped for a swan inspecting the tracks; I’m arriving with the delay.”
Download GridlockGremlin. Be late, but believably."""


def main():
    targets = ["/output/entry.txt"]
    here = os.path.dirname(os.path.abspath(__file__))
    targets.append(os.path.join(here, "entry.txt"))

    written = None
    for path in targets:
        try:
            folder = os.path.dirname(path)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY)
            written = path
            break
        except OSError:
            continue

    if written is None:
        raise SystemExit("could not write entry.txt anywhere")

    print(ENTRY)


if __name__ == "__main__":
    main()
