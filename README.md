# The Milk Filed a Restraining Order

[![make.fun](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be)
[![rank](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/rsronihasan5/u-jackxyz72-the-fridge-texts-at-3am-9738c6be-entry/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be)
[![reward](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/rsronihasan5/u-jackxyz72-the-fridge-texts-at-3am-9738c6be-entry/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be)

Entry for the make.fun bounty **The Fridge Texts at 3AM** by [@rsronihasan](https://x.com/rsronihasan).

> You've opened me four times tonight. Nothing restocked itself, the rice is still rice, and the milk you keep sniffing has filed a restraining order.

(148 characters; gate 1–160.)

## Approach

The fridge calls out the most relatable 3am habit — opening it again and again hoping new food appeared — then lands the twist in the final clause: the repeatedly sniffed milk has taken legal action. Eleven candidates were drafted and scored strictly in
[CANDIDATES.md](CANDIDATES.md); only the strongest was kept.

The line is a three-beat escalation. First, an accusation with a count: four openings tonight, which pictures the owner standing in the fridge light hoping for a restock. Second, a deadpan inventory — nothing restocked itself, the rice is still rice — where the tautology gives the fridge a tired-roommate voice. Third, the turn, saved for the final clause: the milk that keeps getting sniffed for freshness has filed a restraining order. Because the punchline is also the last thing read, it lands the way a real 3am text would.

## Why this candidate won

- One concrete scene everyone recognises, not a generic caption.
- Specific details (four openings, rice, sniffed milk) instead of abstractions.
- The twist arrives only in the final clause, so nothing is given away early.
- 148 of 160 characters: near the gate, with no padding clause.

## Run

```bash
python3 main.py
```

Writes the entry plus a trailing newline to `entry.txt` in
`$MAKEFUN_OUTPUT_DIR` (default `/output`), creating the directory if needed.
The output directory is never removed or cleared, and other files already
present there are left untouched. Python standard library only; running it
repeatedly is idempotent and byte-identical. `main.py` validates the entry
against the kit gate (length, single line, no stray whitespace) before
writing, so an accidental edit fails loudly instead of submitting badly.

## Revision note

A later revision pass re-scored the set with one extra candidate (the
leftovers' group chat, 8.0/10 — see CANDIDATES.md) and tightened
`main.py` validation to also require the deadpan full stop and reject
quotation-mark wrapping. The chosen line itself was not changed: it
still beats every challenger on relatable behaviour plus final-clause
twist, and its wording is kept byte-identical.

## License

MIT — see [LICENSE](LICENSE).
