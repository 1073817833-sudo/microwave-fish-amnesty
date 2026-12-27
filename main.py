#!/usr/bin/env python3
"""Write one ultra-polite rule for the shared office microwave.

The sign is a sticky-note tribunal: Dave's ageing salmon pleads its
case via a 'do not touch' note, and the verdict is amnesty instead
of reheating — a named leftover, its defence, and a kind reversal.
"""

import os
from pathlib import Path

# One polite rule, taped above the microwave door. Kept well inside the
# character gate so it reads at a glance while someone waits.
MAX_RULE_CHARS = 160
RULE = (
    "Kindly grant amnesty to Dave's 3-day-old salmon: if it needs a "
    "sticky note saying 'do not touch,' it must not be reheated."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    assert 1 <= len(RULE) <= MAX_RULE_CHARS, "rule must fit the character gate"
    entry.write_text(RULE + "\n", encoding="utf-8")
    os.chmod(entry, 0o644)
    print(RULE)


if __name__ == "__main__":
    main()
