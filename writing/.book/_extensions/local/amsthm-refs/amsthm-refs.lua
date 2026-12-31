-- Theorem-family citations for the book, in the syntax the pandoc papers use.
--
-- Reference implementation: ~/.pandoc/filters/convert_amsthm_envs.lua (the
-- amsenv filter) turns the same citations into cleveref commands for LaTeX.
-- This filter makes the same item-by-item decisions and emits the two
-- commands custom-numbered-blocks resolves (cnb-3-crossref.lua):
--
--   @thm:key, [@thm:key]      -->  \longref{thm:key}   ("Theorem 2.9")
--   [-@thm:key]               -->  \ref{thm:key}       ("2.9")
--   [see @thm:key, (ii)]      -->  see \longref{thm:key}, (ii)
--   [@thm:a; @lem:b]          -->  \longref{thm:a}; \longref{lem:b}
--   @def:key [@MH73, I §3.1]  -->  \longref{def:key} [@MH73, I §3.1]
--
-- cnb matches one id per command, so a cluster never merges into one command.
-- A cluster with no theorem-family key is left for citeproc. In a mixed
-- cluster, each maximal run of bibliography keys stays one Cite for
-- citeproc, set off by a space.

local language = dofile(os.getenv("HOME") .. "/.pandoc/filters/authoring.lua")
local term_catalogue
local function lookup(key)
  local project = quarto.project.directory
  if not term_catalogue then
    local handle = assert(io.open(pandoc.path.join({project, "._term_registry.json"}), "r"),
      "Run the book's term-registry pre-render step")
    term_catalogue = quarto.json.decode(handle:read("*a"))
    handle:close()
  end
  return term_catalogue[key]
end

local function destination(entry)
  local project = quarto.project.directory
  local href = "#" .. entry.owner
  if quarto.doc.is_format("html") then
    local target = pandoc.path.split_extension(entry.chapter) .. ".html"
    href = pandoc.path.make_relative(
      pandoc.path.join({project, target}),
      pandoc.path.directory(quarto.doc.input_file), true) .. href
  end
  return href
end

function Cite(el)
  local term = language.render_term(el, lookup, destination)
  if term then return term end
  return language.references(el, "tex", "\\longref", false)
end
