"""Read a page of the book that is a file or a directory of chapter files."""

import pathlib
import re
from types import ModuleType

WRITING = pathlib.Path(__file__).resolve().parents[2] / "writing"


def chapters(page: pathlib.Path) -> list[pathlib.Path]:
    """The files of a page: the page itself, or the files the book lists under its directory, in book order."""
    if page.is_file():
        return [page]
    prefix = "" if page == WRITING else re.escape(page.relative_to(WRITING).as_posix()) + "/"
    listing = (WRITING / ".book/_quarto.yml").read_text(encoding="utf-8")
    names = re.findall(rf"^ +- (?:part: )?({prefix}\S+\.md)$", listing, re.M)
    assert names, f"the book lists no chapter under {page}"
    return [WRITING / name for name in names]


def page_text(page: pathlib.Path) -> str:
    """The text of a page, with the chapter files joined in book order."""
    return "\n".join(path.read_text(encoding="utf-8") for path in chapters(page))


def proof_text(text: str, label: str, *, required: bool = True) -> str:
    """Follow the statement ID into the rest of the book if its proof moved off the page."""
    header = re.compile(
        r"^:{3,}[ \t]+\{(?=[^\n]*\.proof(?=[\s}]))"
        rf'(?=[^\n]*\sproves="{re.escape(label)}")',
        re.M,
    )
    if not header.search(text):
        text = page_text(WRITING)
    proofs = []
    for match in header.finditer(text):
        end = text.index("\n:::", match.start())
        proofs.append(text[match.start():end])
    if required and not proofs:
        raise ValueError(f"No proof links to {label}")
    return "\n".join(proofs)


def replay_historical_coble_probe(stem: str, revision: str) -> str:
    """Replay a source-reading report against the committed manuscript it inspected."""
    import subprocess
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
    import subprocess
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
