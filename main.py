# SPDX-License-Identifier: MIT
"""Write the fridge's one-line complaint to the entry output file."""

import os
from pathlib import Path

LINE = (
    "I have kept your 3 a.m. secret for 214 nights and held 4 degrees "
    "for a yogurt that expired in March, yet you tell guests you barely "
    "eat at home. I am the only witness, and I hum about it."
)


def main() -> None:
    here = Path(__file__).resolve().parent
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    if not out_dir.is_absolute():
        out_dir = here / out_dir
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
