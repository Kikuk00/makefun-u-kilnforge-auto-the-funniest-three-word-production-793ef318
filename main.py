"""The Funniest Three-Word Production Outage Alert.

Joke craft: strict form first (exactly three words, then one brief
parenthetical reason). The alert anthropomorphizes the database, and
the parenthetical escalates from a specific 3 a.m. migration to a
40,000-user blast radius, ending on the CEO's calm reaction.
"""

import os

# "Very well" is the understatement that sells it: the CEO has been
# renamed null and is somehow the calmest person in the incident.
LINE = (
    "Database Chose Violence (the 3 a.m. migration renamed 40,000 "
    "users to 'null', including the CEO, who is taking it very well.)"
)

assert 1 <= len(LINE) <= 140, len(LINE)
# Form check: three words before the parenthetical.
assert len(LINE.split("(", 1)[0].split()) == 3


def main() -> None:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
