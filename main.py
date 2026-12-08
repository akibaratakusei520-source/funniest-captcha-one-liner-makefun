#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner - make.fun entry.

Writes a single one-liner, spoken in the CAPTCHA's own voice, to
/output/entry.txt. The gate requires UTF-8 text of 1 to 200 characters,
not only whitespace.

The joke: the machine taunts the human with fake politeness. Robots would
have finished the test already, so the only one struggling here is you -
the machine knows it, and it is enjoying its tiny bit of power.
"""

from pathlib import Path

ONE_LINER = (
    "Click every traffic light to prove you're human. "
    "Relax \u2014 if you were a robot, you'd already be done."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 200


def main() -> None:
    line = ONE_LINER.strip()
    if not line:
        raise SystemExit("one-liner is empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("one-liner must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            f"one-liner is {len(line)} chars, over the {MAX_CHARS}-char cap"
        )
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
