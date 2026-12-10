#!/bin/bash
# Claude Code cloud sessions: Copier and pre-commit, and the git hooks, ready from the first turn.
set -euo pipefail

if [ "${CLAUDE_CODE_REMOTE:-}" != "true" ]; then
  exit 0
fi

cd "${CLAUDE_PROJECT_DIR:-.}"

# renovate: datasource=pypi depName=copier
command -v copier >/dev/null 2>&1 || python3 -m pip install --quiet copier==9.19.1
# renovate: datasource=pypi depName=pre-commit
command -v pre-commit >/dev/null 2>&1 || python3 -m pip install --quiet pre-commit==4.7.0
pre-commit install >/dev/null
