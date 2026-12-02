"""Write the museum placard entry text to the output directory."""

import os
import sys
from pathlib import Path

TEXT = 'Plastic ice cube tray, c. 2026: a flexible twelve-compartment grid that households filled with tap water and froze to cool drinks, then left empty in the freezer for months, each compartment warped by the cycle it was built for.'


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
