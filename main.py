"""A Dog's One-Line Yelp Review.

Writes one short, funny Yelp review, written by a dog about a piece of
dropped cheese, to /output/entry.txt (UTF-8, one line, no trailing
newline) for the make.fun bounty
u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9.

The review was picked by judging seven candidates head to head against
the house judge's own criteria: on-subject dog review, dog logic before
the punchline, a last line that re-reads the rest, one tight line, and
stars that work with the subject. See CANDIDATES.md for the full bracket.
"""

import os
import stat

REVIEW = (
    "Five stars. A piece of cheese fell on the floor and the humans just "
    "stood there watching me eat it, like it was mine all along. It was."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def write_entry(path, text):
    """Write *text* byte-exact to *path*, world-readable, no trailing newline."""
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    write_entry(OUTPUT_PATH, REVIEW)


if __name__ == "__main__":
    main()
