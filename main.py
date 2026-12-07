#!/usr/bin/env python3
"""Lanternfall — writes a four-line original game pitch to /output/entry.txt.

The pitch is one original game idea: a name, a one-sentence hook, the core
loop of the first thirty seconds, and why every run plays differently.
Output is plain UTF-8 text, four lines, under 120 words and 800 characters.
"""

import os

PITCH = (
    "Name: Lanternfall\n"
    "Hook: You are the last lighthouse keeper on a drowned coast, and every ship you save — or doom — redraws tomorrow's shoreline and your keeper's conscience.\n"
    "Core loop: In your first 30 seconds you swing the beam across black water, spot a foundering ship, and choose which rocks to light and which to leave dark.\n"
    "Why replay: Each night the tide deals a new coast, new ships, and new storms, so no two shifts share a map, a rescue, or a consequence, and your logbook of wrecks unlocks new lamps, lenses, and haunted coasts.\n"
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH)
    print(f"Wrote {path}: {len(PITCH)} chars, {len(PITCH.split())} words")


if __name__ == "__main__":
    main()
