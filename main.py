#!/usr/bin/env python3
"""Raccoon With a Mortgage — the fridge's funniest one line.

Craft notes
-----------
The fridge is the perfect narrator: it witnesses both versions of its owner.
First comes the aspirational self, buying spinach "like someone with a
future" — a phrase that quietly admits the future is in doubt. Then the
2 a.m. self appears, eating shredded cheese straight over the open door,
a scene rendered in exact, undignified detail. The closing simile fuses the
two selves: a raccoon, but one with a mortgage — feral behaviour carried
out by someone with adult responsibilities and a payment due. That collision
of animal chaos and financial obligation is the punchline, and it works
because every image before it is concrete and recognisable.

Behaviour
---------
Prints the single judged line and writes it, with a trailing newline, to
``/output/entry.txt`` when that directory exists, otherwise to
``./entry.txt`` in the current working directory. Standard library only.
"""

import os

LINE = (
    "I watch you buy spinach like someone with a future, then eat "
    "shredded cheese over my open door at 2 a.m. like a raccoon with "
    "a mortgage."
)


def output_path() -> str:
    """Return the preferred entry path, falling back to the local directory."""
    return "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"


def main() -> None:
    """Write the judged line to the output file and echo it to stdout.

    One line only: spinach self, cheese self, and raccoon punchline must
    collide in a single sentence for the fridge's verdict to land.
    """
    assert "\n" not in LINE, "entry must stay on one line"
    with open(output_path(), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
