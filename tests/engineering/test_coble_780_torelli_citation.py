"""The Torelli input is cited by a numbered statement, not by an eponym.

The repository's citation standard: every published input is cited by author and
numbered statement (chapter, section, theorem, lemma, definition or exercise), and no
printed page or page offset is written on a page.

The moduli space M_Co of classical Coble surfaces is an open subset of
D^+(T_Co)/O^+(T_Co).  The published statement is [@DK13, Proposition 3.2], applied to
N = <2> + E(2).  The bare reference [@PS71] names a paper and no statement; the
Torelli-type theorem of Pyatetskii--Shapiro and Shafarevich enters through DK13's own
proof, not as an independent input of this book.

The statement was item 3 of prop:coble-period-domain; it is now the lemma
lem:d2a-coble-moduli-quotient, and the proposition keeps the two lattice computations.
"""

from __future__ import annotations

import pathlib
import re

from book_pages import chapters, page_text

ROOT = pathlib.Path(__file__).resolve().parents[2]
MC = ROOT / "writing/coble/lattices-and-moduli/moduli-construction"
LA = ROOT / "writing/coble/lattices-and-moduli/lattices"

LEMMA = "lem:d2a-coble-moduli-quotient"


def _block(text: str, label: str) -> str:
    start = text.index("#" + label)
    body = text.index("\n", start) + 1
    return text[body:text.index("\n:::", body)]


def test_no_bare_eponymous_torelli_citation():
    for path in (*chapters(MC), *chapters(LA)):
        text = path.read_text(encoding="utf-8")
        assert "[@PS71]" not in text, f"{path.name} cites [@PS71] with no numbered statement"


def test_the_lemma_is_a_proved_statement_with_a_numbered_source():
    text = page_text(MC)
    assert "#" + LEMMA in text, sorted(re.findall(r"#(lem:[a-z0-9-]*quotient)", text))
    body = _block(text, LEMMA)
    assert "@DK13, Proposition 3.2" in body
    assert "M_\\Co=D_{\\mathrm{cl}}^{\\mathrm{un}}/\\Orth^+(T_\\Co)" in body
    assert "\\cong\\Omega_{T_\\Co}/\\Orth(T_\\Co)" in body


def test_the_lemma_checks_the_hypotheses_of_the_citation():
    text = page_text(MC)
    assert "#" + LEMMA in text, "the lemma is not on the page"
    proof = text[text.index("#" + LEMMA):]
    proof = proof[proof.index("::: {.proof}"):]
    proof = proof[:proof.index("\n:::")]
    assert "Apply [@DK13, Proposition 3.2, printed p. 513] to $N=\\generators{2}\\oplus E(2)=T_\\Co$" in proof
    assert "the orthogonal complement $N=M^\\perp$ of the invariant lattice $M$ in K3 cohomology" in proof
    assert "@lem:period-quotient-full-domain" in proof
    assert "@thm:coble-classical-substack-is-open-dense-and-proper(2)" in proof


def test_the_proposition_supplies_the_lattices_of_the_lemma():
    text = page_text(MC)
    body = _block(text, "prop:coble-period-domain")
    assert "$X$ is a K3 surface" in body
    assert "\\generators{2}\\oplus \\generators{-2}^{10}" in body
    assert "\\generators{2} \\oplus E_{10}(2)" in body
    assert "@DK13, §3" in body and "@Nik80, Thm. 3.6.2" in body


def _run_all() -> int:
    items = [(name, fn) for name, fn in sorted(globals().items())
             if name.startswith("test_") and callable(fn)]
    failures = 0
    for name, fn in items:
        try:
            fn()
        except AssertionError as exc:
            failures += 1
            print(f"FAIL {name}: {exc}")
        else:
            print(f"ok   {name}")
    print(f"\n{len(items) - failures}/{len(items)} checks pass")
    return failures


if __name__ == "__main__":
    raise SystemExit(_run_all())
