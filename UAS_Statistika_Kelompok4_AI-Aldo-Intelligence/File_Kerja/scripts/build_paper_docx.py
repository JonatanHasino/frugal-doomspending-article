"""Rebuild the DOCX manuscript from docs/paper/paper.md."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from frugal_doom.reporting import build_paper_docx  # noqa: E402


def main() -> int:
    path = build_paper_docx()
    print(f"[OK] Manuscript written to: {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
