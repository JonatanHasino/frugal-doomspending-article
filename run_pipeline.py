"""Thin entry point so the repository can be run without installation.

Usage::

    python run_pipeline.py
    python run_pipeline.py --build-paper
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from frugal_doom.pipeline import main  # noqa: E402

if __name__ == "__main__":
    raise SystemExit(main())
