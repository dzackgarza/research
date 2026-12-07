"""Exact discriminant indices for the two universal Coble monodromy groups.

Retain the historical transcript as an arithmetic control, and check the current
proved result independently of the historical conjectural group identification.
"""

from __future__ import annotations

import pathlib


ROOT = pathlib.Path(__file__).resolve().parents[2]


def test_the_index_form_is_on_a_page():
    page = ROOT / "writing/dissertation/GAPS.md"
    text = page.read_text(encoding="utf-8")
    block = text.split("### Existing stable-cusp action and index statements", 1)[1].split("### Scope", 1)[0]
    assert r"$\Gamma_\Co$ and the actual degree-two group $\Gamma_{\Co,2}$" in block
    assert r"$46\,998\,591\,897\,600$ and $696\,729\,600$" in block
    assert r"[H:H\cap\widetilde\Orth^+(T_\Co)]=\abs{\rho(H)}" in block
    assert "@thm:gamma-co-is-the-stack-monodromy" in block
    assert "@lem:coble-monodromy-reverse-reduction" in block
    assert "@prop:coble-discriminant-group" in block
    assert "@rmk:gamma-co-stable" in block
    assert "@prop:d2b-index-exact" in block
    lattices = ROOT / "writing/coble/lattices-and-moduli"
    unmarked = (lattices / "lattices/period-domain-embeddings.md").read_text(encoding="utf-8").split("#rmk:gamma-co-stable ", 1)[1].split("\n:::", 1)[0]
    polarized = (lattices / "moduli-construction/the-family-of-degree-two-polarized-coble-surfaces.md").read_text(encoding="utf-8").split("#prop:d2b-index-exact", 1)[1].split("\n:::", 1)[0]
    assert r"its stable subgroup has index $46\,998\,591\,897\,600$" in unmarked
    assert r"[\Gamma_{\Co,2}:\widetilde\Orth^+(T_\Co)]=696\,729\,600" in polarized
    assert 46_998_591_897_600 == 67_456 * 696_729_600


def test_the_arithmetic_is_checked():
    probe = ROOT / "computations/reports/coble_658-index-narrowing-probe.py"
    transcript = (ROOT / "computations/reports/coble_658-index-narrowing-probe-run.txt").read_text(
        encoding="utf-8")
    import contextlib
    import io
    ns = {}
    exec(compile(probe.read_text(encoding="utf-8"), str(probe), "exec"), ns)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        ns["main"]()
    assert buf.getvalue() == transcript
    assert "|P| = 46998591897600 / 67456 = 696729600  = 2^14 * 3^5 * 5^2 * 7" in transcript
    assert "|P| = |W(E_8)| = 696,729,600" in transcript
    assert "verdict: the lemma holds" in transcript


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
    raise SystemExit(1 if _run_all() else 0)
