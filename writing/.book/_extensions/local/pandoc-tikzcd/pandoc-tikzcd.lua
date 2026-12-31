-- Pass 1 of scripts/docs_render.py gives only the numbers of the book, and a compiled
-- figure changes no number.
if os.getenv("DOCS_PASS") == "1" then
  return {}
end

local home = os.getenv("HOME")
assert(home and home ~= "", "pandoc-tikzcd.lua: HOME is not set")

local filter_environment = setmetatable({}, { __index = _G })
local filter_chunk, load_error =
  loadfile(home .. "/.pandoc/filters/tikzcd.lua", "t", filter_environment)
assert(filter_chunk, load_error)
filter_chunk()

local render_raw_block = assert(
  filter_environment.RawBlock,
  "pandoc-tikzcd.lua: canonical filter did not define RawBlock"
)
local render_raw_inline = assert(
  filter_environment.RawInline,
  "pandoc-tikzcd.lua: canonical filter did not define RawInline"
)

return {
  {
    Pandoc = function(document)
      return document:walk({
        RawBlock = render_raw_block,
        RawInline = render_raw_inline,
      })
    end,
  },
}
