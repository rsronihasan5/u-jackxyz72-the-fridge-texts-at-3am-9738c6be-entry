#!/usr/bin/env python3
"""Write the chosen one-line entry to entry.txt in the output directory."""
import os
from pathlib import Path

ENTRY = "You've opened me four times tonight. Nothing restocked itself, the rice is still rice, and the milk you keep sniffing has filed a restraining order."
GATE_MAX = 160


def main() -> None:
    assert 1 <= len(ENTRY) <= GATE_MAX, f"entry length {len(ENTRY)} outside 1-{GATE_MAX}"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote entry.txt ({len(ENTRY)} chars) to {out_dir}")


if __name__ == "__main__":
    main()
