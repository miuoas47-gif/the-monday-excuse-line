#!/usr/bin/env python3
"""The Monday Excuse Line — a make.fun program/v1 entry.

Writes one funny Monday excuse line to the output file. Deterministic:
no arguments, no randomness, no network, no clock reads. Running it twice
produces byte-identical output.
"""

import os

DEFAULT_OUTPUT = "/output/entry.txt"

EXCUSE = (
    "Sorry I'm late \u2014 my alarm clock took Monday off, "
    "my coffee machine went on strike, "
    "and my car keys are still in weekend mode."
)


def main() -> int:
    out_path = os.environ.get("ENTRY_OUTPUT") or DEFAULT_OUTPUT
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
