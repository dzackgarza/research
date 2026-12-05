"""Historical arithmetic control and its application to the actual stack images (research#658)."""

from __future__ import annotations

import contextlib
import io
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
PROBE = ROOT / "computations/reports/coble_658-polarized-not-kernel-probe.py"
TRANSCRIPT = ROOT / "computations/reports/coble_658-polarized-not-kernel-probe-run.txt"


def test_the_transcript_is_the_script_output():
    ns = {}
    exec(compile(PROBE.read_text(encoding="utf-8"), str(PROBE), "exec"), ns)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        ns["main"]()
    assert buf.getvalue() == TRANSCRIPT.read_text(encoding="utf-8")

def test_the_swap_is_a_non_trivial_element_of_the_polarized_group():
    out = TRANSCRIPT.read_text(encoding="utf-8")
    assert "the swap s of e', f': integral True, isometry True, fixes h True" in out
    assert "acts trivially on A_{T_Co}: False" in out
    assert "preserves the E8(2) part of A_{T_Co}: True" in out
    assert "and swaps the two classes [e'/2], [f'/2] of A_{U(2)}: True" in out

def test_the_conclusion_is_stated_without_overclaiming():
    out = TRANSCRIPT.read_text(encoding="utf-8")
    assert "NOT contained in ker(rho_{T_Co})" in out
    assert "which this probe does not decide" in out
    assert "verdict: the discriminant kernel is strictly smaller than Gamma_{Co,2}." in out

def test_the_polarized_contrast_is_recorded():
    page = ROOT / "writing/coble/cusp-correspondence/enriques-to-coble-cusp-correspondence.md"
    text = page.read_text(encoding="utf-8")
    proof = text.split("#cor:coble-lifting-under-conjecture", 1)[1].split("#prop:cusp-correspondence-descends", 1)[0]
    assert r"s\in R_{\gent}\cap\Orth^+(T_\Co)" in proof
    assert "@prop:gamma-co-images(3)" in proof
    assert "@thm:gamma-co-is-the-stack-monodromy" in proof
    assert "Neither group lies in the discriminant kernel" in proof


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
