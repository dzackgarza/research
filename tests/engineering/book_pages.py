"""Read a page of the book that is a file or a directory of chapter files."""

import pathlib
import re

WRITING = pathlib.Path(__file__).resolve().parents[2] / "writing"


def chapters(page: pathlib.Path) -> list[pathlib.Path]:
    """The files of a page: the page itself, or the files the book lists under its directory, in book order."""
    if page.is_file():
        return [page]
    prefix = re.escape(page.relative_to(WRITING).as_posix())
    listing = (WRITING / ".book/_quarto.yml").read_text(encoding="utf-8")
    names = re.findall(rf"^ +- ({prefix}/\S+\.md)$", listing, re.M)
    assert names, f"the book lists no chapter under {page}"
    return [WRITING / name for name in names]


def page_text(page: pathlib.Path) -> str:
    """The text of a page, with the chapter files joined in book order."""
    return "\n".join(path.read_text(encoding="utf-8") for path in chapters(page))


def proof_text(text: str, label: str) -> str:
    """Read the proof for this ID without including intervening statements."""
    header = rf'^:{{3,}}[ \t]+\{{(?=[^\n]*\.proof\b)(?=[^\n]*\sproves="{re.escape(label)}")'
    match = re.search(header, text, re.M)
    if match is None:
        raise ValueError(f"No proof links to {label}")
    return text[match.start():text.index("\n:::", match.start())]
