# Docs hosting and annotation

## Docs hosting surfaces

The docs book ships as a Quarto site (`writing/.book/_quarto.yml`, `project.type: book`) in three surfaces.

`writing/` holds only authored prose. Every piece of Quarto machinery — the config, the
extensions, the Lua filters, the CSS, the bibliographies, the render cache and the build
output — lives in `writing/.book/`, which is the project root. Each part of the book is
symlinked into that directory (`index.md`, `category-theory`, `coble`, `data`), so book
membership is what `ls writing/.book` shows, and the writing that is not site content
(the dissertation, talks, exams, research statement) is excluded simply by not being
linked in. Edit the real file under `writing/`; the symlink is only how Quarto reaches it.

- **Local site** — http://lattice-research.localhost/, served by nginx from
  `/var/www/static-sites/lattice-research`, which points to a finished release
  copied from `writing/.book/_site`. `just docs-deploy` rebuilds it: the gate runs
  first, so a book with a broken citation or a dangling reference never reaches
  the served copy. Local site updates use an explicit docs-deploy; the push gate does not render
  or deploy. GitHub Pages has a separate push-triggered docs workflow. The dashboard picks
  the site up on its own — it lists every directory under `/var/www/static-sites` that
  has an `index.html`, and takes the card's name from that page's `<title>`.

  `just docs-lint FILE` checks the book's sources and renders one page into a
  per-invocation scratch directory under `writing/.book/.tmp/`, removed on exit.
  It does not change `_site` or run the whole-site resource and dependency-graph
  publication steps.

- **Local preview** — `just docs-preview` serves `writing/.book` at http://localhost:7654/
  with live reload, for tight edit-and-look work. Run
  it when the owner asks for it and stop it when that work is done: it is not a service, and `docs-check`
  refuses to start while it is running, because the two renders write the same
  intermediate paths and corrupt each other.

- **Published site** — GitHub Pages at https://dzackgarza.github.io/research/ (`build_type: workflow`, branch `main`), deployed by `.github/workflows/docs.yml`. The site-url is recorded in `_quarto.yml` (`book.site-url`). The lattice database is published separately, at https://dzackgarza.github.io/lattice-database/, from its own repository.

- **GitHub wiki** — the repo's native GitHub wiki is **disabled** (no `wiki/` ref exists; `hasWiki: true` in API but no commits).
  Do not conflate "the wiki" (historical name for the docs book, migrated via PR #272 "wiki-book-migration") with the GitHub wiki feature.
  The book under `writing/` is the wiki's successor.

A push of `main` that changes `writing/` triggers `docs.yml` and redeploys Pages; local edits do not appear on the published site until pushed.

The two gates read different bibliographies. `just docs-check` copies `~/.pandoc/bib/references.bib`, the working copy of the `pandoc-config` clone; `docs.yml` clones that repository's `main`. While the working copy holds an uncommitted bib edit, the local gate and the CI gate disagree on which citation keys are undefined.

## Docs feedback

The Hypothesis-based `annotate` feedback cycle is retired.
Its successor, [math-pdf-reader](https://github.com/dzackgarza/math-pdf-reader), reads PDFs; it does not annotate the rendered book.

When the owner gives feedback on a page, by message or otherwise:

- **Discuss before editing.** Feedback identifies a concern; it is not an implementation instruction.
  Before changing any artifact, discuss the intended update with the owner and obtain explicit approval.
- For mathematical feedback, establish the correct theory and the source that states it before proposing prose.
- Do not make a reflexive local correction from the quoted span or from memory: confirm that the proposed change fits the document's global mathematical story.
- Map a page URL such as `localhost:7654/category-theory/Roadmap.html` to its source, here `writing/category-theory/Roadmap.md`, and edit the real file under `writing/`.
  With `just docs-preview` running, each touched page re-renders live.
