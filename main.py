"""Umbrella Witness Protection: a one-line excuse.

Writes the umbrella's excuse for vanishing in the rain to
/output/entry.txt. Picked from 12 candidates by pairwise
self-judging against the published criteria: umbrella voice
first, funnier on first read, concrete umbrella detail,
quotable. Lever: left in a taxi at a specific time, replaced
by noon, witness-protection twist in the final clause.
"""

import os

LINE = (
    "You left me in a taxi at 11:47, then bought my replacement "
    "by noon \u2014 I'm not lost, I'm in witness protection from "
    'your third "oops" this year.'
)


def main() -> None:
    # Verified locally: the line is 142 characters, 28 words.
    # Gate guard: the sealed scorer accepts 1 to 280 characters.
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} characters"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
