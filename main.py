#!/usr/bin/env python3
"""Write the funniest thing your phone would say if it could talk.

One line, in the phone's own voice, to /output/entry.txt.
Standard library only; no network, no secrets, no input files.
"""
# The joke lands because the phone sounds more exhausted than its owner.
import os

ENTRY = (
    "I've been at 1% for an hour \u2014 I'm not dying, I'm just dramatic. "
    "Plug me in before I fake my death at 2 a.m. out of spite."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
