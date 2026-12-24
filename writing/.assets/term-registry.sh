#!/usr/bin/env bash
set -euo pipefail
# A partial render of scripts/docs_render.py uses the registry that the script made once.
if [[ "${DOCS_PART:-}" == 1 ]]; then
    exit 0
fi
root="$(cd "$(dirname "$(readlink -f "$0")")/../.." && pwd)"
uv run --script "${root}/scripts/docs_terms.py" --project . --registry ._term_registry.json
