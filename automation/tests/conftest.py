# Copyright (c) 2026 Mustafa Uzumeri. Licensed under the MIT License; see LICENSE.
"""Put automation/src/docs on the path so the flat docs-tool imports resolve in tests."""
from __future__ import annotations

import sys
from pathlib import Path

DOCS = Path(__file__).resolve().parents[1] / "src" / "docs"
if str(DOCS) not in sys.path:
    sys.path.insert(0, str(DOCS))
