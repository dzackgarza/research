#!/usr/bin/env bash
set -euo pipefail
export TEXINPUTS=".:${PANDOC_DIR:?}/styles//:$PANDOC_DIR/figures:$PANDOC_DIR/config//:"
case "${1:?Specify statement or bibliography}" in
    statement)
        shift
        pandoc ResearchStatement.md --columns=200 --from=markdown+tex_math_single_backslash \
            --lua-filter="$PANDOC_DIR/filters/include.lua" \
            --filter=pandoc-crossref \
            --lua-filter="$PANDOC_DIR/filters/convert_amsthm_envs.lua" \
            --template="$PANDOC_DIR/templates/research_paper.tex" \
            --biblatex --bibliography="$PANDOC_DIR/bib/references.bib" \
            --pdf-engine=latexmk --pdf-engine-opt=-pdf "$@" \
            -V date="$(date '+%B %e, %Y')" -o ResearchStatement.pdf
        ;;
    bibliography)
        pandoc annotated-bibliography.md --citeproc --bibliography="$PANDOC_DIR/bib/references.bib" \
            --pdf-engine=lualatex -o annotated-bibliography.pdf
        ;;
    *)
        printf '%s\n' "Specify statement or bibliography." >&2
        exit 2
        ;;
esac
