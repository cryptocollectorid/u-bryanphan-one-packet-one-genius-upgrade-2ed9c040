#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — a single-sentence entry.

Writes one irresistible sentence (at most 180 characters) naming the
single best real-world upgrade for a packet of instant noodles to
``/output/entry.txt`` (override with ``ENTRY_OUTPUT_PATH`` for tests).

Drafts considered, judged on deliciousness first, then practicality
for a home cook, then vivid sensory detail:

* Chili crisp plus a jammy egg — fiery and rich, but two upgrades.
* Garlic-chili butter poured over the top — fragrant, yet mostly aroma.
* Peanut butter whisked into the broth — creamy, but it hijacks the flavour.
* An egg-yolk and Kewpie-mayo emulsion tempered with hot broth — one
  technique, pantry staples, and it rebuilds the broth itself into
  something silky and slow-simmered tasting. This one won.
"""

import os
import sys
from pathlib import Path

# The entry: one sentence, English only, within the 180-char gate
# (178 chars; 180 bytes in UTF-8, so it passes either way it is counted).
# "Stream" is the tempering move that keeps the yolk from scrambling,
# and "every slurp" sells the texture a chef would judge first.
ENTRY = (
    "Whisk a raw egg yolk with Kewpie mayo and grated garlic in the bowl, "
    "then slowly stream in the hot broth and noodles — every slurp turns "
    "silky, creamy, glossy, and tonkotsu-rich."
)

MAX_CHARS = 180
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(text: str) -> None:
    """Fail loudly unless *text* is one sentence of 1-180 characters."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Exactly one sentence-ending mark, at the very end.
    if text[-1] not in ".!?" or sum(text.count(c) for c in ".!?") != 1:
        raise ValueError("entry must be exactly one sentence")


def main() -> int:
    """Validate, write, and read back the entry; return an exit code."""
    validate(ENTRY)
    output = Path(os.environ.get("ENTRY_OUTPUT_PATH", DEFAULT_OUTPUT))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")

    # Read-back verification: what landed on disk must match exactly.
    written = output.read_text(encoding="utf-8").strip()
    if written != ENTRY:
        print(f"read-back mismatch in {output}", file=sys.stderr)
        return 1
    validate(written)
    print(f"Wrote {len(written)} chars to {output}: {written}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
