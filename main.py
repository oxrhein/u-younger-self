"""One Line to Your Younger Self.

Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output).
Stdlib only. Never writes into the repo folder (the grader mounts it
read-only).
"""

import os
from pathlib import Path

LINE = (
    "Keep the cracked phone \u2014 the number you're about to delete "
    "tonight is the one that calls you home ten years from now."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    payload = LINE.encode("utf-8")
    entry.write_bytes(payload)
    # Byte-exact read-back verification: fail hard if what landed on
    # disk is not exactly the line (no trailing newline, no extra bytes).
    if entry.read_bytes() != payload:
        raise SystemExit("entry.txt does not match the line byte for byte")
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise SystemExit("line fails the 1-200 char gate")


if __name__ == "__main__":
    main()
