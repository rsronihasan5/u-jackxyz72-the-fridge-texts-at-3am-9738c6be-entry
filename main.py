#!/usr/bin/env python3
"""The Milk Filed a Restraining Order — a one-line make.fun entry.

Bounty prompt
-------------
One line a fridge would text its owner at 3am; the funniest and most
relatable line wins. The kit gate is 1-160 characters on a single line.

Joke mechanism
--------------
The line is built as a three-beat escalation, all inside one concrete
scene the reader has personally lived:

1. Accusation with a count. "You've opened me four times tonight" is
   specific (four, not "again") and immediately pictures the owner
   standing in the fridge light, hoping new food has materialised.
2. Deadpan inventory. "Nothing restocked itself, the rice is still
   rice" refuses the fantasy in flat fridge logic. The tautology
   "the rice is still rice" is the rhythm beat: it sounds like a
   tired roommate, not an appliance manual.
3. Final-clause twist. Only the last clause turns: the milk the
   owner keeps sniffing — the universal "is this still good?" ritual
   — "has filed a restraining order". Saving the legal escalation
   for the very end means the punchline is also the last thing read,
   which is exactly how a 3am text would land.

Candidate scoring summary (full table in CANDIDATES.md)
--------------------------------------------------------
Ten original candidates were drafted and scored strictly on: one
concrete scene, specific detail, twist saved for the final clause,
show-not-tell, and length near the gate without padding.

- Chosen line: 9.2/10, 148 chars — relatable behaviour plus twist.
- Runner-up (ageing chicken asks for a lawyer): 8.7/10, 127 chars;
  grosser than relatable, and the owner does less in the scene.
- Ex's hot sauce eviction: 8.5/10, 86 chars; sharp, but it is a
  relationship joke rather than a 3am fridge text.
- The remaining seven scored 8.3 down to 6.8: each either restated
  the premise, explained its own joke, or lacked a concrete owner
  action for the judge to picture.

At 148 of 160 characters the winner uses the gate without padding:
every clause either sets the scene or pays it off.

Output contract
---------------
Running this module writes the entry, plus exactly one trailing
newline, to ``entry.txt`` inside the directory named by the
``MAKEFUN_OUTPUT_DIR`` environment variable (default ``/output``).
The directory is created if missing and is never removed, so the
script is safe to run repeatedly: the output is byte-identical on
every run (idempotent). Standard library only; no network, no
input, no randomness.
"""

import os
from pathlib import Path

# The chosen entry, kept verbatim. Do not edit the wording: the
# character count, the three-beat rhythm, and the final-clause twist
# were all scored exactly as written here.
ENTRY = "You've opened me four times tonight. Nothing restocked itself, the rice is still rice, and the milk you keep sniffing has filed a restraining order."

# Kit gate: a single line of between 1 and 160 characters.
GATE_MIN = 1
GATE_MAX = 160

# File name the grader expects inside the output directory.
OUTPUT_FILENAME = "entry.txt"


def validate_entry(entry: str) -> None:
    """Check the entry against every kit rule before writing it.

    Raises AssertionError with a precise message if any rule fails,
    so a future edit that breaks the gate fails loudly here instead
    of silently producing an invalid submission file.
    """
    # Length gate: non-empty and no longer than the kit allows.
    assert GATE_MIN <= len(entry) <= GATE_MAX, (
        f"entry length {len(entry)} outside {GATE_MIN}-{GATE_MAX}"
    )
    # Exactly one line: no embedded newline or carriage return.
    assert "\n" not in entry, "entry must be a single line"
    assert "\r" not in entry, "entry must not contain carriage returns"
    # No leading/trailing whitespace: the file adds one newline, and
    # stray spaces would change the judged text and its length.
    assert entry == entry.strip(), "entry must not have outer whitespace"
    # No tabs or double spaces: the scored line uses single spaces.
    assert "\t" not in entry, "entry must not contain tabs"
    assert "  " not in entry, "entry must not contain double spaces"
    # Revision tightening: the text-message voice ends on a full
    # stop (the restraining order is a verdict, not a question),
    # and it must not be wrapped in quotation marks, which would
    # make the fridge quote itself instead of texting directly.
    assert entry.endswith("."), "entry must end with a full stop"
    assert not entry.startswith(('"', "'")), "entry must not be quoted"


def output_directory() -> Path:
    """Return the output directory, honouring MAKEFUN_OUTPUT_DIR.

    An unset or empty variable falls back to ``/output``, matching
    the make.fun runner's default mount point.
    """
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Validate the entry, then write it to entry.txt.

    The output directory is created with parents if needed and is
    never deleted or cleared, so other files already present there
    are left untouched. Writing is a plain overwrite of entry.txt,
    which keeps repeated runs byte-identical.
    """
    validate_entry(ENTRY)
    out_dir = output_directory()
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / OUTPUT_FILENAME
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT_FILENAME} ({len(ENTRY)} chars) to {out_dir}")


if __name__ == "__main__":
    main()
