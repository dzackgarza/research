"""Red test first: the sextic base's group and the two indices are on no page.

LEMMA (to be proved).  For T = 10A_1, P = <H> + L with L = A_1^10, Q = P^perp = T_Co,
the monodromy group Gamma_T of Yu--Zheng--Zhong (Theorem 3.4, Proposition 6.5(ii)) is

    Gamma_{10A_1} = O^+(T_Co) cap rho-bar^{-1}(Theta),

with Theta = gamma * rho-bar_M(S_10) * gamma^{-1}, |Theta| = 10!, and

    [Gamma_{10A_1} : Otilde^+(T_Co)] = 10!,   [O^+(T_Co) : Gamma_{10A_1}] = |O(q)|/10! = 12951552,

so Otilde^+(T_Co) is properly contained in Gamma_{10A_1}, which is properly contained in O^+(T_Co).

The page carried the identification only as a citation to YZZ25 and the index only as an
inequality (dividing 10!).  This test is RED until both are proved statements on the page.
"""

from __future__ import annotations

import pathlib
import re

from book_pages import page_text

ROOT = pathlib.Path(__file__).resolve().parents[2]
LATTICES = ROOT / "writing/coble/lattices-and-moduli/lattices"

OQ = 46998591897600
TEN_FACTORIAL = 3628800
INDEX_SEXTIC = 12951552


def test_the_arithmetic_of_the_two_indices():
    assert TEN_FACTORIAL * INDEX_SEXTIC == OQ
    assert OQ // TEN_FACTORIAL == INDEX_SEXTIC
    assert 2**13 * 3 * 17 * 31 == INDEX_SEXTIC


def _blocks(text: str) -> dict[str, str]:
    out = {}
    for m in re.finditer(r"^:{3,}\s*\{[^}\n]*#([\w:.-]+)", text, re.M):
        start = m.end()
        end = text.find("\n:::", start)
        out[m.group(1)] = text[start:end]
    return out


def test_the_sextic_identification_is_a_proved_statement():
    text = page_text(LATTICES)
    blocks = _blocks(text)
    assert "thm:gamma-co-sextic-group" in blocks, sorted(k for k in blocks if "sextic" in k)
    body = blocks["thm:gamma-co-sextic-group"]
    assert "\\Gamma_{10A_1}" in body
    assert "\\bar\\rho^{-1}(\\Theta)" in body
    assert "\\widetilde\\Orth^+(T_\\Co)" in body
    assert "10!" in body
    assert "12\\,951\\,552" in body or "12951552" in body
    assert "\\subsetneq" in body
    proof_start = text.index("#thm:gamma-co-sextic-group")
    proof = text[proof_start:proof_start + 9000]
    for key in ("YZZ25, Prop. 6.5", "YZZ25, Lemma 6.7",
                "YZZ25, Thm. 3.4", "Nik80, Cor. 1.5.2"):
        assert key in proof, key


def test_the_corollary_points_at_the_proved_identification():
    text = page_text(LATTICES)
    corollary = _blocks(text)["cor:gamma-co-inclusions"]
    assert "@thm:gamma-co-is-stable" in corollary
    assert "relative index $10!$" in corollary
    assert "@thm:gamma-co-is-the-stack-monodromy" in corollary
    theorem = _blocks(text)["thm:gamma-co-sextic-group"]
    assert "\\widetilde\\Orth^+(T_\\Co)\\subsetneq\\Gamma_{10A_1}\\subsetneq\\Orth^+(T_\\Co)" in theorem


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
