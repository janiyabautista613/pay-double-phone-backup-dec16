# SPDX-License-Identifier: MIT
"""Write the one-line entry to entry.txt in the output directory."""

import os
from pathlib import Path

ENTRY = (
    "I'd gladly pay double for my $2.99-a-month phone backup: the night my "
    "phone slipped off a ferry into the sea, it already held 11 years of "
    "family photos and Dad's 14-second voice note, laughing mid-sneeze — "
    "$5.98 a month to keep hearing him laugh."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
