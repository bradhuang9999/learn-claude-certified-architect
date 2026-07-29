#!/usr/bin/env python3
"""Create a self-contained static package without ref/ PDFs."""

from __future__ import annotations

import shutil
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DESTINATION = (ROOT / "dist").resolve()


def main() -> int:
    if DESTINATION.parent != ROOT or DESTINATION.name != "dist":
        raise RuntimeError(f"unsafe package destination: {DESTINATION}")

    temporary = Path(tempfile.mkdtemp(prefix=".site-package-", dir=ROOT))
    try:
        shutil.copy2(ROOT / "index.html", temporary / "index.html")
        shutil.copytree(ROOT / "assets", temporary / "assets")
        shutil.copytree(
            ROOT / "docs",
            temporary / "docs",
            ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
        )
        if DESTINATION.exists():
            shutil.rmtree(DESTINATION)
        temporary.rename(DESTINATION)
    except Exception:
        shutil.rmtree(temporary, ignore_errors=True)
        raise

    print(f"Packaged static site: {DESTINATION}")
    print("Serve with: python3 -m http.server 8000 --directory dist")
    return 0


if __name__ == "__main__":
    sys.exit(main())
