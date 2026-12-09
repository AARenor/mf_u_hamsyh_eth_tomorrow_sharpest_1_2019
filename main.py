"""Write the make.fun entry for bounty u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4."""

import os
import sys
from pathlib import Path

TEXT = "Tomorrow's 4pm ETF flow number prints and the cleaning lady unplugs the lamp. Long ETH on the inflow, wrong at $3,087. That lamp stays dark past midnight."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
