"""One-line Yelp review of living with my human, written by the dog.

The joke is a status reversal the dog can actually observe: the human
holds the leash and thinks he is in charge, while the dog chooses the
route and the human trails behind carrying the poop bag like staff.
"""

import os

MAX_CHARS = 199

# Revised from a 243-char draft that spelled the rating out in words
# and explained the reversal twice; the stars now carry the verdict
# up front and the closing line lands the loyalty the rating implies.
REVIEW = (
    "★★★★☆ He thinks the leash means he's walking me, yet I pick "
    "every lamppost and he trails behind carrying my poop in a "
    "little bag like staff. Slow with dinner, elite at ear "
    "scratches. Not moving out."
)

# Stock material the brief warns against, plus its own worked examples.
BANNED = ("kibble", "slipper", "neighbour", "neighbor", "good boy",
          "squirrel", "mailman", "belly rub")


def validate(line: str) -> str:
    """Return the line if it fits the gate, else raise with the reason."""
    if not line.strip():
        raise ValueError("review is empty")
    if "\n" in line:
        raise ValueError("review must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"review is {len(line)} chars, cap is {MAX_CHARS}")
    lowered = line.lower()
    for word in BANNED:
        if word in lowered:
            raise ValueError(f"review uses stock material: {word}")
    if "★" not in line:
        raise ValueError("a Yelp review needs its star rating")
    return line


def main() -> None:
    line = validate(REVIEW)
    print(line)
    # The grader reads /output/entry.txt; fall back to a local out/
    # folder so the same program is testable outside the sandbox.
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        os.makedirs("out", exist_ok=True)
        with open("out/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line + "\n")


if __name__ == "__main__":
    main()
