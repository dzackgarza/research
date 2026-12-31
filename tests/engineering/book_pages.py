"""Read the book through the same chapter, statement and proof index as the CLI."""

import json
import pathlib
import re
import subprocess
from functools import cache
from runpy import run_path
from types import ModuleType

ROOT = pathlib.Path(__file__).resolve().parents[2]
WRITING = ROOT / "writing"
TERM_LITERAL = run_path(str(ROOT / "scripts/pandoc_authoring.py"))["TERM_LITERAL"]


@cache
def _sources(writing: pathlib.Path) -> dict:
    """Build the index once per test process, using the book query's source fingerprint."""
    output = subprocess.check_output(
        ["uv", "run", "--quiet", "--script", str(ROOT / "scripts/docs_query.py"),
         "--project", str(writing / ".book"), "--cache", ".tmp/docs-query/index.pickle", "sources"],
        cwd=writing.parent,
    )
    return json.loads(output)


def chapters(page: pathlib.Path) -> list[pathlib.Path]:
    """List the chapters under a directory in book order."""
    if page.is_file():
        return [page]
    paths = (WRITING.parent / name for name in _sources(WRITING)["chapters"])
    files = [path for path in paths if path.is_relative_to(page)]
    assert files, f"the book lists no chapter under {page}"
    return files


def _display(text: str) -> str:
    """Read inline terms with their declared spelling, keeping formulas and citations intact."""
    def display(match: re.Match) -> str:
        return _sources(WRITING)["terms"][match[1] or match[2]]

    text = TERM_LITERAL.sub(display, text)
    return re.sub(r"\[([^]\n]+)\]\{\.other-sense\}", r"\1", text)


def page_text(page: pathlib.Path) -> str:
    """Read the chapters of a page with the same term displays as the published book."""
    return _display("\n".join(path.read_text(encoding="utf-8") for path in chapters(page)))


def _span_text(span: dict) -> str:
    """Include the opening fence and exclude the closing fence."""
    lines = (WRITING.parent / span["file"]).read_text(encoding="utf-8").splitlines()
    return _display("\n".join(lines[span["start"] - 1:span["end"] - 1]))


def statement_text(label: str, *, body: bool = False) -> str:
    """Read the exact labelled block, independently of which chapter contains it."""
    text = _span_text(_sources(WRITING)["blocks"][label])
    return text.partition("\n")[2] if body else text


def proof_text(label: str, *, required: bool = True) -> str:
    """Read all and only the proofs explicitly linked to a statement."""
    spans = _sources(WRITING)["proofs"].get(label, [])
    if required and not spans:
        raise ValueError(f"No proof links to {label}")
    return "\n".join(map(_span_text, spans))


def replay_historical_coble_probe(stem: str, revision: str) -> str:
    """Replay a source-reading report against the committed manuscript it inspected."""
    import sys
    import tempfile

    root = WRITING.parent
    probe = f"computations/reports/coble_658-{stem}-probe.py"
    transcript = probe.replace(".py", "-run.txt")
    sources = [
        probe,
        "writing/coble/lattices-and-moduli/lattices.md",
        "writing/coble/cusp-correspondence/enriques-to-coble-cusp-correspondence.md",
    ]
    scratch = root / ".scratch"
    scratch.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=scratch) as directory:
        checkout = pathlib.Path(directory)
        for relative in sources:
            target = checkout / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(subprocess.check_output(["git", "show", f"{revision}:{relative}"], cwd=root))
        output = subprocess.check_output([sys.executable, str(checkout / probe)], cwd=checkout)
    original = subprocess.check_output(["git", "show", f"{revision}:{transcript}"], cwd=root)
    assert output == original == (root / transcript).read_bytes()
    return output.decode("utf-8")


def replay_coble_probe(probe: pathlib.Path) -> str:
    """Run the committed report through its executable entry point."""
    import sys

    return subprocess.check_output([sys.executable, str(probe)], cwd=WRITING.parent).decode("utf-8")


def run_standalone_checks(module: ModuleType, suffix: str = "") -> int:
    """Run the module's zero-argument regression checks and report failures."""
    items = [(name, fn) for name, fn in sorted(vars(module).items()) if name.startswith("test_") and callable(fn)]
    failures = 0
    for name, fn in items:
        try:
            fn()
        except AssertionError as exc:
            failures += 1
            print(f"FAIL {name}: {exc}")
        else:
            print(f"ok   {name}")
    print(f"\n{len(items) - failures}/{len(items)} checks pass{suffix}")
    return failures
