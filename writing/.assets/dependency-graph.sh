#!/usr/bin/env bash
set -euo pipefail

out="${QUARTO_PROJECT_OUTPUT_DIR:?post-render step run outside Quarto}"

if [[ "${DOCS_LINT:-}" == 1 || "${DOCS_PART:-}" == 1 ]]; then
    exit 0
fi

root="$(cd "$(dirname "$(readlink -f "$0")")/../.." && pwd)"

uv run --script "${root}/scripts/docs_dependency_graph.py" \
    --project . --registry ._htmlbook_xref.json --out "${out}/dependency-graph" 2>&1 |
    tail -n 1
