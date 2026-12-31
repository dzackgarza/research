-- Quarto runs this extension under its own script name. Give the shared
-- filter the same path it sees when Pandoc loads it directly.
local script = assert(os.getenv("HOME")) .. "/.pandoc/filters/citation-forms.lua"
local environment = setmetatable({PANDOC_SCRIPT_FILE = script}, {__index = _G})
return assert(loadfile(script, "t", environment))()
