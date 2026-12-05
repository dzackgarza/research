"""Exact image of the stable cusp map (research#658).

The necessary root-orthogonality criterion and original witness computation
are retained; the stable orbit theorem establishes the full divisibility-two
image, as distinct from the single point in the full quotient.
"""

from __future__ import annotations

import pathlib



ROOT = pathlib.Path(__file__).resolve().parents[2]
PAGE = ROOT / "writing/coble/cusp-correspondence/enriques-to-coble-cusp-correspondence.md"
REGISTER = ROOT / "writing/open-questions.md"
PROBE = ROOT / "computations/reports/coble_658-image-witness-probe.py"
TRANSCRIPT = ROOT / "computations/reports/coble_658-image-witness-probe-run.txt"



def test_the_criterion_is_on_the_page():
    text = PAGE.read_text(encoding="utf-8")
    assert "\\beta_\\ten\\bigl(\\tilde w,\\ \\gamma^{-1}k\\bigr) = 0" in text
    assert "orthogonal to a $(-2)$-vector in the $\\Gamma_\\En$-orbit of $k$" in text


def test_the_witness_is_verified_exactly():
    out = TRANSCRIPT.read_text(encoding="utf-8")
    assert "k = e~ - f~                  square  -2  divisibility 1  primitive True" in out
    assert "delta = e~ - f~ + f~'        square  -2  divisibility 1  primitive True" in out
    assert "w = 2e~ + e~'                square   0  divisibility 2  primitive True" in out
    assert "w . delta = 0   (the cheap test: orthogonal to a (-2)-vector)" in out
    assert "e~' . k = 0   (orthogonal to k itself, so its class is in the image)" in out
    assert PROBE.is_file()


def test_the_probe_reproduces_its_transcript():
    """The committed transcript is the committed script's output, not a hand-written record."""
    ns = {}
    exec(compile(PROBE.read_text(encoding="utf-8"), str(PROBE), "exec"), ns)
    import io
    import contextlib
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        ns["main"]()
    assert buf.getvalue() == TRANSCRIPT.read_text(encoding="utf-8")


def test_the_printed_statement_is_cited_where_the_residue_is_stated():
    out = TRANSCRIPT.read_text(encoding="utf-8")
    assert "AEGS25, printed p. 587" in out
    assert "Namikawa, Math. Ann. 270 (1985), Thm. 2.13" in out
    assert "unique (-2)-vector of T_En modulo O(T_En)" in out


def test_the_register_records_the_completed_integral_correspondence():
    text = REGISTER.read_text(encoding="utf-8")
    row = next(l for l in text.splitlines() if "The integral cusp correspondence" in l)
    assert "research#658" in row
    assert "are established inputs" in row
    assert "#prop:cusp-map-injective" in PAGE.read_text(encoding="utf-8")
    assert "#thm:coble-strong-lifting" in PAGE.read_text(encoding="utf-8")


def test_the_image_of_phi_is_recorded():
    text = PAGE.read_text(encoding="utf-8")
    statement = text.split("#prop:cusp-map-onto-criterion", 1)[1].split("\n:::", 1)[0]
    assert r"The stable cusp map $\Phi$ is a bijection onto the divisibility-$2$ cusps of $\bD(\ten)/\Gamma_\En$." in statement
    assert "Its composite with passage to the full Enriques quotient has a single image point." in statement
    proof = text.split("#prop:cusp-map-onto-criterion", 1)[1].split("::: {.proof}", 1)[1].split("\n:::", 1)[0]
    for label in ("@prop:cusp-map-surjective-on-classes", "@thm:sterk-line-fibres", "@thm:enriques-spinor-orbit-agreement"):
        assert label in proof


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
