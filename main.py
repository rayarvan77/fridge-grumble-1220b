"""What the Fridge Grumbles at 2 AM — make.fun entry.

Writes one refrigerator complaint (at most 139 characters)
to /output/entry.txt, falling back to output/entry.txt locally.
"""

import os

LINE = (
    "I'm not a nightlight, a therapist, or a portal to Narnia "
    "\u2014 I'm a fridge holding one pickle and your 2 AM bad decisions."
)


def main() -> None:
    # The gate accepts 1..139 UTF-8 characters on a single line.
    assert 1 <= len(LINE) <= 139
    assert "\n" not in LINE
    if os.path.isdir("/output"):
        target_dir = "/output"
    else:
        target_dir = os.path.join(os.getcwd(), "output")
    os.makedirs(target_dir, exist_ok=True)
    path = os.path.join(target_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
