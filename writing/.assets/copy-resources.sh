#!/usr/bin/env bash
set -euo pipefail

out="${QUARTO_PROJECT_OUTPUT_DIR:?post-render step run outside Quarto}"
mkdir -p "${out}/category-theory"

if [[ "${DOCS_LINT:-}" == 1 || "${DOCS_PART:-}" == 1 ]]; then
    exit 0
fi

for file in category-theory/lean/category-graph.html category-theory/lean/category-graph.dot; do
    [ -f "${file}" ] || { echo "copy-resources: ${file} is missing" >&2; exit 1; }
    cp -L --remove-destination --no-preserve=mode "${file}" "${out}/category-theory/"
done

for tree in data coble/reference coble/papers; do
    [ -d "${tree}" ] || { echo "copy-resources: ${tree} is missing" >&2; exit 1; }
    mkdir -p "${out}/$(dirname "${tree}")"
    cp -RL --remove-destination --no-preserve=mode "${tree}" "${out}/$(dirname "${tree}")/"
done
