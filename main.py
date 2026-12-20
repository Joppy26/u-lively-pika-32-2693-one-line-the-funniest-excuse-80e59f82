#!/usr/bin/env python3
"""Write the one-line sick-day excuse to entry.txt deterministically."""

import os
from pathlib import Path

LINE = (
    "Sorry, I can't come in today; I ate gas-station sushi to prove a point, "
    "and the point is now proving itself in both directions."
)


def main() -> None:
    assert LINE == LINE.strip(), "line must have no edge whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    payload = (LINE + "\n").encode("utf-8")
    assert len(payload) <= 160, f"entry.txt would be {len(payload)} bytes, over 160"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(payload)
    print(LINE)


if __name__ == "__main__":
    main()
