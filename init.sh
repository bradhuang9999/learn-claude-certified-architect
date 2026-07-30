#!/usr/bin/env bash
set -euo pipefail

repo_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$repo_dir"

echo "Repository: $repo_dir"
echo "Branch: $(git branch --show-current)"
echo "Commit: $(git rev-parse --short HEAD)"

for required in \
  AGENTS.md \
  CLAUDE.md \
  claude-progress.md \
  feature_list.json \
  session-handoff.md \
  docs/BOOK.md \
  docs/COVERAGE.md \
  epub/claude-architect-listening-edition.md \
  epub/claude-architect-listening-edition.epub
do
  if [[ ! -f "$required" ]]; then
    echo "FAIL: missing required file: $required" >&2
    exit 1
  fi
done

python3 -m json.tool feature_list.json >/dev/null
python3 scripts/validate_site.py
node --check assets/app.js
git diff --check

python3 - <<'PY'
from pathlib import Path
import zipfile

epub = Path("epub/claude-architect-listening-edition.epub")
with zipfile.ZipFile(epub) as archive:
    bad_entry = archive.testzip()
    if bad_entry is not None:
        raise SystemExit(f"FAIL: corrupt EPUB entry: {bad_entry}")
    if archive.read("mimetype") != b"application/epub+zip":
        raise SystemExit("FAIL: invalid EPUB mimetype")
print(f"PASS: EPUB archive ({epub.stat().st_size:,} bytes)")
PY

echo "PASS: standard startup and smoke checks"
