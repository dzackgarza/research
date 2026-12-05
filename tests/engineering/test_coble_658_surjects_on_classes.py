"""Check the stable cusp image and its discriminant class count."""

from __future__ import annotations

import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]


def test_the_class_surjectivity_is_on_a_page():
    """The page carries prop:cusp-map-surjective-on-classes, with its current scope."""
    page = ROOT / "writing/coble/cusp-correspondence/enriques-to-coble-cusp-correspondence.md"
    text = page.read_text(encoding="utf-8")
    assert "#prop:cusp-map-surjective-on-classes" in text
    start = text.index("#prop:cusp-map-surjective-on-classes")
    block = text[start:text.index("\n:::", text.index("::: {.proof}", start))]
    assert "exactly the $527$ nonzero isotropic classes" in block
    assert "v\\mapsto[\\eta(v)/2]" in block
    assert "is a bijection" in block


def test_the_two_counts_agree_with_the_book():
    """The lemma's arithmetic: |A_{T_En}| = 2^10 with 527 isotropic classes, and the same 527 for T_Co,
    which is what thm:coble-zero-cusp-count(2) counts as the stable 0-cusps."""
    probe = ROOT / "computations/reports/coble_658-class-surjectivity-probe.py"
    transcript = (ROOT / "computations/reports/coble_658-class-surjectivity-probe-run.txt").read_text(
        encoding="utf-8")
    import contextlib
    import io
    ns = {}
    exec(compile(probe.read_text(encoding="utf-8"), str(probe), "exec"), ns)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        ns["main"]()
    assert buf.getvalue() == transcript
    assert "T_En: rank 12, |A| = 1024, nonzero isotropic classes = 527" in transcript
    assert "T_Co: rank 11, |A| = 2048, nonzero isotropic classes = 527" in transcript
    assert "verdict: the lemma holds" in transcript


if __name__ == "__main__":
    for name, test in sorted(globals().copy().items()):
        if name.startswith("test_") and callable(test):
            test()
