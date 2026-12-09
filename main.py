#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single-sentence entry to /output/entry.txt (or to a path given
as the first argument). The text is fixed, so repeated runs produce
byte-identical output.
"""

import sys
from pathlib import Path

# The entry: one sentence, one upgrade. Chili crisp is the pick because
# a single spoonful brings oil, crunch, garlic, heat and tingle at once.
ENTRY = (
    "Swirl a heaped spoon of chili crisp through the hot noodles so its "
    "ruby oil, crunchy garlic and tingling Sichuan pepper coat every "
    "glossy strand in chef-level heat."
)

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 180
DEFAULT_OUTPUT = Path("/output/entry.txt")


def check_gate(text: str) -> None:
    """Self-check mirroring the contest gate; raise SystemExit on failure."""
    if not (GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS):
        raise SystemExit(
            f"gate: entry is {len(text)} characters, "
            f"must be {GATE_MIN_CHARS}-{GATE_MAX_CHARS}"
        )
    if not text.strip():
        raise SystemExit("gate: entry is only white space")
    if "\n" in text or "\r" in text:
        raise SystemExit("gate: entry must be a single line")
    # Round-trip through UTF-8 to prove the bytes we write are valid.
    text.encode("utf-8").decode("utf-8")


def resolve_output(argv: list[str]) -> Path:
    """Use the optional path argument, else the contest default."""
    if len(argv) > 2:
        raise SystemExit(f"usage: {argv[0]} [output_path]")
    return Path(argv[1]) if len(argv) == 2 else DEFAULT_OUTPUT


def main(argv: list[str]) -> int:
    check_gate(ENTRY)
    target = resolve_output(argv)
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = ENTRY.encode("utf-8")
    target.write_bytes(payload)
    print(f"wrote {len(ENTRY)} characters ({len(payload)} bytes) to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
