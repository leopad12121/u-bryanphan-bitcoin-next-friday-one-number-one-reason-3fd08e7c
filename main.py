"""Bitcoin Next Friday: One Number, One Reason — one text to /output/entry.txt. Deterministic."""

import os
from pathlib import Path

LINE = 'BTC closes Friday at $49,850: up 11% in a week while fear sits at 7 and funds stay net short — that is squeeze fuel, not a fresh selloff.'


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
