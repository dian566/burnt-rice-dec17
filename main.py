#!/usr/bin/env python3
"""Save the Burnt Rice: A Three-Step Kitchen Rescue — make.fun entry.

Writes exactly three short steps (English) to rescue the edible top layer
of a freshly cooked pot of rice whose bottom has scorched, to
/output/entry.txt. The steps favour what a home cook can do right away
with a pot, lid, spoon, bowl and a slice of bread: keep the saved rice
fluffy, keep charred bits out, and cut the burnt smell.
"""

import os

ENTRY = (
    "1. Off the heat, lid on, rest 5 minutes so steam loosens the top "
    "without stirring smoke through it.\n"
    "2. Spoon only the pale, fluffy rice into a warm bowl, stopping "
    "above the crust; never scrape.\n"
    "3. Lay bread over the bowl 2 minutes to drink the burnt smell, "
    "then fluff gently."
)


def validate(entry: str) -> None:
    """Enforce the bounty gate before anything is written.

    The sealed scorer accepts UTF-8 text of 1 to 280 characters that is
    not only white space; the brief also demands exactly three steps.
    Fail loudly here rather than ship an entry the gate would refuse.
    """
    if not entry.strip():
        raise ValueError("entry is blank")
    if not 1 <= len(entry) <= 280:
        raise ValueError(f"entry is {len(entry)} characters, gate is 1-280")
    entry.encode("utf-8")  # raises if not encodable as UTF-8
    steps = [line for line in entry.splitlines() if line.strip()]
    if len(steps) != 3:
        raise ValueError(f"entry has {len(steps)} steps, brief wants exactly 3")
    for number, step in enumerate(steps, start=1):
        if not step.startswith(f"{number}. "):
            raise ValueError(f"step {number} is not numbered in order: {step!r}")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
