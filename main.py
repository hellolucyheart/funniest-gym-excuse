"""The Funniest Gym Excuse — make.fun bounty entry.

Writes a single original one-line excuse for skipping the gym today
to /output/entry.txt. Standard library only, no network access, fully
deterministic: the same line is produced on every run.
"""

import os

ENTRY = (
    "My legs are still sore from Tuesday's squats, so I'm skipping "
    "the gym and doing my reps walking to the fridge instead \u2014 "
    "twelve steps, no rest between sets."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Self-check against the competition gate before writing: the entry
    # must be one line of 1-200 characters, not only white space.
    line = ENTRY.strip()
    if not line or len(line) > 200 or "\n" in line:
        raise ValueError("entry violates the 1-200 character one-line gate")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
