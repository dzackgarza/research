# Quarto traps in this layout

This directory is the Quarto project root; the parts of the book reach it as symlinks from `writing/`. Quarto's symlink support is partial and its failures are silent, so each constraint below is a verified measurement, not a guess.
Upstream: [quarto-cli#4167](https://github.com/quarto-dev/quarto-cli/issues/4167), [#5807](https://github.com/quarto-dev/quarto-cli/issues/5807), [#9069](https://github.com/quarto-dev/quarto-cli/issues/9069).

The one fact underneath all of them: **Quarto resolves a project-relative path against this directory, but pandoc runs with its working directory at the real location of the input.** For every symlinked part those differ by exactly one level, at every input depth.

## A filter given as a path is not found

`filters: [stacks-tags.lua]` fails with `cannot open ../stacks-tags.lua`. Package the filter as an extension under `_extensions/local/` and name it.
Extension filters are resolved by name and are immune.

## Anything pandoc opens itself must live in `.assets/`

The bibliographies and the header includes are opened by pandoc, so their relative path lands one level above this directory — that is, in `writing/`. They are kept in `writing/.assets/`, reached from here through a symlink, so both tools find them.
Assets Quarto resolves and copies (the stylesheet) need none of this.

## A directory in `resources:` copies nothing, and says nothing

Quarto's resource collection walks the project directory and does not enter a symlink, with or without a glob.
`resources: [data]` and `resources: [data/**]` both produce an empty result and no warning.
Single named files still work and stay in `_quarto.yml`; the resource trees are copied by `.assets/copy-resources.sh` as a post-render step.

## A book renders exactly `book.chapters`, and nothing else

`project: type: book` publishes the files `book.chapters` names.
Nothing else reaches the site: not a file discovered in the project directory, not one named explicitly in `project: render:`, not one matched by a glob there.
The skip is silent — the render reports success and the page simply does not exist.

**This has nothing to do with symlinks.** Measured twice in isolated projects, once with the extra pages behind a symlink and once with them in a real directory inside the project root: in both, `render:` named four files, `chapters:` named two, and exactly the two chapters were produced.

So there is **no way to have a page that renders and is searchable but stays out of the sidebar** in a book project.
A page is a chapter or it is not published.
The alternatives are to list it, or to generate standalone HTML the way `category-theory/lean/category-graph.html` does and link to it from a chapter.

(A `website` project does render discovered files.
A book does not.)

## A book sidebar has exactly two levels, and the book type is not optional

`book.chapters` takes parts, and a part takes chapters.
That is the whole depth.
A `part:` nested inside a part's `chapters:` is rejected by the schema — and the message blames the *outer* part, so it reads as though parts were never allowed.
`book.sidebar.contents`, which in a website project accepts arbitrary `section:` nesting, is accepted by the book schema and then ignored: the rendered sidebar is built from `chapters:` regardless, one level deep.

So a readable tree has to be spent on the parts.
Ninety chapters under two parts put a ninety-row flat list on every page; the same chapters under nineteen parts are nineteen collapsed rows.
Grouping costs nothing else as long as each part is a *contiguous run* of the existing order — chapter numbers are positional, so a regrouping that moves no chapter changes no number and no cross-reference.

Note what this rules out.
The obvious escape — move to a `website` project, which does nest — would break every cross-file crossref, and the category-theory part has 173 of them (against 78 that stay inside one file).
Cross-file `@ref` is a book feature.
The book type is load-bearing, not a default someone picked.

## Two Quarto processes on one project corrupt each other

Quarto renders each input to a sibling `.html` beside the source, then moves it into `_site`. Two processes — a `quarto preview` left running and a `quarto render` from the gate — write and move the same intermediate paths, and one steals the other's file.
The symptom is a rename failure naming a file that "does not exist", on a different chapter each run.

A writer outside Quarto does the same thing: an agent editing prose in a directory during a render can remove an intermediate before Quarto reaches it.
Do not run a full render while another process is writing under `writing/`.

`scripts/docs_render.py` renders the book with several Quarto processes. Each has its own copy of this directory, with its own `_site`, `.quarto` and registry, and each chapter is rendered by one process only, so no two processes write one path.

`docs_check.py` stops if a preview is listening, because the failure is otherwise read as a defect in the book.

## A part replaced by a copy renders green

If a symlink here is replaced by a real copy — which a rename-into-place writer will do — the book renders perfectly from the copy while the copy and the prose drift apart.
`docs_check.py` checks every linked part before rendering, for that reason.

## `ruamel.yaml` does not round-trip `_quarto.yml`

Loading and dumping this file with the obvious comment-preserving YAML library reattaches comment blocks across item boundaries, truncates the item they were attached to, and reindents every list in the file.
Edit `_quarto.yml` by line and parse it afterwards to check the structure, rather than round-tripping it.

Reported by a parallel session that hit it while merging chapter entries; the damage was caught before it was committed.

## The numbered-block registry is one file, and the render must run twice

`custom-numbered-blocks` resolves `\ref` and `\longref` (which `amsthm-refs` emits for `@thm:x` and `[-@thm:x]`) through a registry it writes to disk as `._htmlbook_xref.json`.

**Upstream, the registry is per directory.** Upstream writes the registry as a bare relative filename, so it lands in pandoc's working directory, which is the directory of each chapter. Upstream also identifies a chapter by its basename. With chapters at nested paths, each topic directory got its own registry, `\longref{thm:x}` resolved only within one directory, and 188 of 525 references in the Coble part rendered as nothing. Pandoc drops an unmatched macro rather than printing it, so nothing showed the loss.

The book therefore uses the fork `dzackgarza/custom-numbered-blocks`, branch `project-root-registry`, installed under `_extensions/dzackgarza/`. It writes one registry at the project root, and it identifies a chapter by its path relative to the project root, as `book.render` lists it. A link to a block in another chapter is made relative to the directory of the page that contains the link. Chapters are listed in `_quarto.yml` at their paths in the topic tree. Do not reinstall upstream over the fork: the references across directories would disappear without an error.

**The gate renders twice.** The registry is built as the render proceeds, so a first pass reaches only blocks in chapters it has already processed and every forward reference is dropped.
The registry is written to disk and read back at the start of each chapter, so a second pass resolves them all.
`scripts/docs_render.py` therefore renders the book twice — the same reason a LaTeX document is compiled twice — and `docs_check.py` and CI both use it, so a fresh clone gets both passes. It compares the registry of the second pass with that of the first and stops if they differ.

`docs-check` cannot see a dropped reference directly: its check looks for Quarto's `quarto-unresolved-ref` marker in the rendered HTML, and a reference the block filter dropped never became a Quarto crossref.
Its check 7 reads the source instead: every `@thm:x` must name a block that some chapter declares.

## The gate needs the project to itself, and a preview will take it back

Quarto renders each chapter to `<chapter>.html` beside the project file and then moves it into `_site`. Two Quarto processes on this project therefore move each other's intermediates, and the failure reads as

```
ERROR: NotFound ... rename '.../writing/.book/index.html' -> '.../_site/index.html'
```

on whichever chapter lost the race — never on the one that is actually at fault.

`docs-check` refuses to start when a preview is running.
It used to test the port, which is the wrong signal: a preview binds :7654 only after its first render completes, so the whole of that first render is a window in which the port is free and the gate will start.
It tests for the process now.

That still leaves the case where a preview starts *during* a gate run — another session, or `just docs-preview` from an editor.
There is no lock between them, so the gate fails, and the aborted render leaves one chapter's `.html` at the project root which fails the *next* run on a different chapter.
The gate clears those strays before rendering, so one interruption no longer keeps every later run red; but a gate run still needs a window with no preview in it.

## `link-citations: true` swallows a link placed inside a citation

`link-citations: true` makes citeproc wrap the whole rendered citation -- the author-date text *and* its prefix and suffix -- in one anchor pointing at the bibliography entry.
A `pandoc.Link` inserted into that suffix by an earlier filter therefore becomes a nested `<a>`, which HTML writers are not allowed to emit, so the writer keeps the link text and silently drops the `href`.

The failure is invisible in the source and in the rendered prose: the words are all there, they are simply not clickable, and the gate has nothing to report because the citation itself resolves.
`stacks-tags.lua` hit this and now returns a list -- the `Cite` followed by a separate bracketed `Link` -- so the tag link sits beside the citation rather than inside it.

Any filter that wants a hyperlink attached to a citation has to do the same.

## A `.remark` div with a colon ID crashes Quarto's crossref stage

Quarto treats the classes `proof`, `remark` and `solution` as its own proof types (`proof_types` in `quarto_cli/share/filters/main.lua`). In the normalize stage, `parse_proof_div` turns such a div into a Proof node.
The crossref stage then derives the reference type from the ID, which it expects in the form `type-key`. A colon ID such as `#rmk:key` gives no type, and the render stops with `table index is nil` in `add_crossref`.

A user filter without `at:` runs at pre-quarto, after normalize, so it cannot intervene.
The `amsthm-divs` extension hides each reserved class that `custom-numbered-blocks` also numbers: it renames the class at pre-ast and restores it at pre-quarto.
Today that is only `remark`. `.proof` divs take no ID, and Quarto still renders them.

## A fence that does not start a block does not make a block

Pandoc's `fenced_divs` opens a div only where a block may start, so a `:::` line written directly under a line of prose is absorbed into that paragraph: the fence, its attributes and its `#id` become text, and the div never exists.
The page then renders prose where a proposition, a lemma or a figure belongs, and the label is not registered.
For a `fig-` div this surfaces, because Quarto resolves the reference and reports `quarto-unresolved-ref`; for the theorem family it does not, because `amsthm-refs` rewrites `@prop:x` into `\longref{prop:x}` and `custom-numbered-blocks` drops an id it never registered, so the words disappear while check 7 still passes on the source.
A blank line above every opening fence is the rule; a closing fence may abut the prose it follows.

The same silence covers an attribute block written with LaTeX escapes: `title=\"...\"` does not parse, the whole fence line becomes text, and nothing else on the line differs, so it reads correctly in a diff.
Doubled control sequences inside the math of such a block are the same defect one level down: pandoc keeps `\\Orth` verbatim inside `$...$`, and its HTML writer then warns `Could not convert TeX math`.

Reconcile the two before believing a page: the ids a page declares are the matches of `^:::\s*{...#id`, and the ids pandoc parses are the `Div` identifiers of `pandoc -f markdown -t native <page>`.
`.scratch/div_sweep.py` does this over `writing/`.
Blocks lost this way and found this way: `prop:cusp-map-not-onto` and `prop:cusp-map-separates-mod-two`, whose fences sat under prose and whose swallowing also took the `fig-enriques-coble-correspondence` figure below them; `prop:odd-unimodular-rank-one-transitivity`, escaped quotes and doubled macros throughout; and `fig-classical-dynkin-foldings` in the dissertation.

## Pandoc splits `\dynkin[options]E6` after the options

Pandoc's markdown reader takes a LaTeX command as raw TeX only through its bracketed and braced arguments.
In `\dynkin[label]E6` the type letter and rank are bare tokens, so the raw inline ends at `]` and `E6` becomes ordinary text.
The figure filter then compiles `\dynkin[label]` alone, and TeX stops with `Argument of \end has an extra }`.

Write the braced form that the `dynkin-diagrams` package also accepts: `\dynkin[label]{E}{6}`, and `\dynkin[label]{A}{}` for a diagram of arbitrary rank.
The whole call is then one raw inline, which `tikzcd.lua` renders as an inline SVG.

## Raw TeX that no filter handles disappears from the HTML

Pandoc's HTML writer omits a raw `tex` block or inline.
A figure whose source the TikZ filter does not recognise therefore renders as its caption alone, with no warning, and the gate passes because nothing is unresolved.
`tikzcd.lua` recognises a block that opens `tikzpicture` or `tikzcd`, an `\input` of a `.tikz`/`.tikzcd` file or of any file whose body opens one of those environments, and an inline `\dynkin`.
After adding a figure in another form, look at the rendered page.

## `coxiter` reads its graph on standard input

`/usr/local/bin/coxiter` (in the Sage image at that path) takes the Coxeter graph from *standard input*: passing a file path, `-f path`, or an option such as `--help` all give `Error while reading graph: EMPTY_FILE`, even when the file is present inside the proot. The format is one header line `<vertices> <dimension>` and then one line `<i> <j> <m>` per edge, 1-indexed, `m` the Coxeter weight (`0` for infinity, `1` for a dotted edge); unlisted pairs are orthogonal. Worked inputs and full outputs: `computations/reports/coble_TEn-chambers_K1.coxiter`, `_K2.coxiter`, and the run file beside them.

## A one-page render replaces the whole served site

`quarto render <page> --to html` in a book project first empties `output-dir`, then writes the one page. `just docs-lint <page>` therefore leaves `writing/.book/_site`, which nginx serves as the local site, with that page alone, and its post-render copy step then fails:

```
cp: cannot create regular file '.../writing/.book/_site/category-theory/': Not a directory
```

Observed on 2026-11-10 with `just docs-lint coble/lattices-and-moduli/local-systems-of-lattices-and-monodromy.md`: `_site` held only `coble/`, `index.html`, `search.json` and `site_libs/` afterwards. A cross-reference to an anchor on a page that was not rendered in the same run (`@sec-orientation-characters`) is also reported as unresolved, although the source check passes.

`just docs-deploy` rebuilds the full site. To check a page's source, run `python3 scripts/docs_check.py --source` alone; it does not touch `_site`.

## The post-render copy dereferences symlinks, so one broken one fails a good render

The post-render step copies `data`, `coble/reference`, `coble/papers` and the
CategoryTheory diagram into `_site` with `cp -RL`, so it follows symlinks. A tracked
symlink in one of those trees whose target is missing therefore fails the run *after*
the whole book has rendered, and the gate reports it as a render failure:

```
cp: cannot stat 'coble/reference/aegs-pars.svg': No such file or directory
docs-check: `quarto render` failed on pass 1 (exit 1)
```

That is what happened on 2026-11-18: `writing/coble/reference/aegs-pars.svg` and
`aegs-par2.svg` were tracked symlinks to `/home/dzack/.pandoc/figures/vector/aegs-paper/`,
an absolute path outside this repository, and the two files named there are in no
version control — `pandoc-config` tracks no `aegs-paper/*par*` file, and every PDF in
that directory is a 130-byte Git LFS pointer on this machine, which is also why
`scripts/docs_figures.py` stops at `A2RootSystem.png is an unresolved Git LFS pointer`.

Both symlinks are gone as of research#672: the page that embedded them names the printed
panels instead ([@AEGS25, Figures 7 and 8, printed pp. 594--595]), which is what
`writing/toric-geometry.md` does for the two TikZ sources that exist in no figure tree
(research#765). A figure for the book is either a file this repository holds or a printed
statement; a path into `~/.pandoc` is neither, and after this it fails a clone's gate.

Read the message before believing a render is broken: the html of every chapter is in
`_site` when this fires, which is how the pages of research#672 were checked.
