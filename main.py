#!/usr/bin/env python3
"""Writes one line: a video game character's Yelp review of their player.

Gate: /output/entry.txt, UTF-8, 1 to 199 characters, not only whitespace.
"""

import os

# Candidates drafted for this entry; the chosen line is LINE below.
CANDIDATES = [
    "★★☆☆☆ Hoards 99 potions 'for the final boss,' dies to a rat with a "
    "full backpack. The final boss sends his regards. He never met us.",
    "★☆☆☆☆ Left me standing in a swamp for three hours, came back and "
    "asked why I was dead. Sir, I am not a lawn ornament. I have a sword.",
    "★★☆☆☆ Skips every cutscene, then asks who the villain is. He was "
    "monologuing, Kevin. For nine minutes. With subtitles.",
    "★☆☆☆☆ Jumped off the same cliff 12 times 'to check fall damage.' "
    "It works. It has always worked. My knees filed this review.",
]

LINE = (
    "★☆☆☆☆ Died to the same spike pit 47 times and still sprints in "
    "like it owes him money. I'm the one with the health bar, Kevin. "
    "The one star is for the respawn button."
)


def write_entry() -> str:
    """Write LINE to /output/entry.txt; fall back to ./output locally."""
    for out_dir in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(LINE)
            return path
        except OSError:
            continue
    raise OSError("no writable output directory")


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert LINE.strip()
    assert "\n" not in LINE
    write_entry()


if __name__ == "__main__":
    main()
