# -*- coding: utf-8 -*-
"""Backward-compatible entrypoint delegating to studio.runtime.antigravity.session_start."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from studio.runtime.antigravity.session_start import main  # noqa: E402

if __name__ == "__main__":
    main()
