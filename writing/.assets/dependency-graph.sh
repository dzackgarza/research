#!/usr/bin/env bash
set -euo pipefail

out="${QUARTO_PROJECT_OUTPUT_DIR:?post-render step run outside Quarto}"

if [[ "${DOCS_LINT:-}" == 1 || "${DOCS_PART:-}" == 1 ]]; then
    exit 0
fi

root="$(cd "$(dirname "$(readlink -f "$0")")/../.." && pwd)"

log="$(mktemp)"
trap 'rm -f -- "$log"' EXIT
if ! uv run --script "${root}/scripts/docs_dependency_graph.py" \
    --project . --literature --registry ._htmlbook_xref.json --out "${out}/dependency-graph" >"$log" 2>&1; then
    tail -n 30 "$log" >&2
    exit 1
fi
tail -n 1 "$log"

uvx --from 'git+https://github.com/mathlib-initiative/literature-links@v1.0.2' \
    literature-links validate --root "${out}/dependency-graph" "${out}/dependency-graph/book.lit.jsonl"
