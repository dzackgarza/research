"""Check the meridian lemma and its explicit arithmetic witness."""

from __future__ import annotations

import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]


def test_the_meridian_lemma_is_on_a_page():
    """The page carries lem:meridian-kernel, including its proof."""
    page = ROOT / "writing/coble/cusp-correspondence/enriques-to-coble-cusp-correspondence.md"
    text = page.read_text(encoding="utf-8")
    assert "#lem:meridian-kernel" in text
    start = text.index("#lem:meridian-kernel")
    block = text[start:text.index("\n:::", text.index("::: {.proof}", start))]
    assert "Eichler transvection" in block
    assert "Then $\\Gamma\\subseteq\\ker\\rho$" in block
    assert "s_\\delta(x) - x" in block


def test_the_smallest_case_is_verified_by_the_probe():
    """The lemma's smallest case: T_Co, d = h + a_1, tau_{e',v} with v = 2h + a_1 + a_3."""
    probe = ROOT / "computations/reports/coble_658-meridian-lemma-probe.py"
    transcript = (ROOT / "computations/reports/coble_658-meridian-lemma-probe-run.txt").read_text(encoding="utf-8")
    import contextlib
    import io
    ns = {}
    exec(compile(probe.read_text(encoding="utf-8"), str(probe), "exec"), ns)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        ns["main"]()
    assert buf.getvalue() == transcript
    assert "d = h + a_1:  d^2 = -2" in transcript
    assert "s_d        integral True  isometry True  g(x)-x in L on the dual generators True" in transcript
    assert "tau_{u,v}  integral True  isometry True  g(x)-x in L on the dual generators True" in transcript
    assert "verdict: the meridian lemma is PROVED" in transcript


if __name__ == "__main__":
    for name, test in sorted(globals().copy().items()):
        if name.startswith("test_") and callable(test):
            test()
