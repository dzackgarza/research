#!/usr/bin/env bash
set -euo pipefail
root="$(cd "$(dirname "$(readlink -f "$0")")/../.." && pwd)"
uv run --script "${root}/scripts/docs_terms.py" --project . --registry ._term_registry.json
