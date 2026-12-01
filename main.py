#!/usr/bin/env python3
"""TIDEKEEPER - a one-line game pitch, written deterministically.

Entry for make.fun bounty "Pitch a Game in One Line"
(u-shino-pitch-a-game-in-one-line-a0014c57).

The program writes exactly one line (<=140 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
The line names the game, shows its hook, and conjures a moment of play:
you are the moon, dragging the tides to strand pirate ships - then
rescuing the very sailors you wrecked.

Deterministic: no randomness, no network, no input files, no clock.
The same run always writes the same bytes.
"""

import os
import sys

PITCH = "TIDEKEEPER: play the moon — drag the tides to strand pirate ships, then rescue the sailors you wrecked."

MAX_CHARS = 140


def main() -> int:
    if not 1 <= len(PITCH) <= MAX_CHARS:
        print(f"pitch is {len(PITCH)} characters, must be 1-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if not PITCH.strip():
        print("pitch is blank", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    # Write straight to the destination path (never via a temp file),
    # so the grader can read it as another user.
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH)
    os.chmod(out_path, 0o644)

    # Round-trip check: what was written must read back byte-identical.
    with open(out_path, "rb") as f:
        if f.read() != PITCH.encode("utf-8"):
            print("round-trip mismatch", file=sys.stderr)
            return 1

    print(f"wrote {len(PITCH)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
