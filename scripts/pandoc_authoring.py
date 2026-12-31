"""Load the trusted user-level Pandoc language independently of the book build."""
from pathlib import Path
from runpy import run_path

_root = Path.home() / ".pandoc/filters"
INPUTS = (_root / "authoring.py", _root / "authoring.json", _root / "citation-forms.json")
_owner = run_path(str(INPUTS[0]))
PREFIX_CLASS = _owner["PREFIX_CLASS"]
CLASS_NAMES = _owner["CLASS_NAMES"]
book_key_kind = _owner["book_key_kind"]
resolve = _owner["resolve"]
authored_key = _owner["authored_key"]
locator_url = _owner["locator_url"]
BLOCK_PREFIX = _owner["BLOCK_PREFIX"]
LANGUAGE = _owner["LANGUAGE"]
TERM_PREFIX = _owner["TERM_PREFIX"]
TERM_LITERAL = _owner["TERM_LITERAL"]
term_uses = _owner["term_uses"]
DEFINING = _owner["DEFINING"]
forms = _owner["forms"]
Form = _owner["Form"]
