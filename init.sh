#!/usr/bin/env bash
set -euo pipefail

repo_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$repo_dir"

echo "Repository: $repo_dir"
echo "Branch: $(git branch --show-current)"
echo "Commit: $(git rev-parse --short HEAD)"

for required in AGENTS.md CLAUDE.md claude-progress.md feature_list.json session-handoff.md docs/zh-Hant/curriculum.yml docs/zh-Hant/curriculum.json docs/zh-Hant/GLOSSARY.md; do
  if [[ ! -f "$required" ]]; then
    echo "FAIL: missing required file: $required" >&2
    exit 1
  fi
done

python3 -m json.tool feature_list.json >/dev/null
python3 scripts/build_curriculum.py --check
python3 scripts/validate_site.py
node --check assets/app.js
git diff --check

echo "PASS: standard startup and smoke checks"
