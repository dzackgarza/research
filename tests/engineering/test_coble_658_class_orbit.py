"""The witness and its exact stable-orbit reduction (research#658).

Retain the historical computation, including its explicit transporter, and
check the proof of the witness's image membership on the cusp page.
"""

from __future__ import annotations

import contextlib
import io
import pathlib



ROOT = pathlib.Path(__file__).resolve().parents[2]
PROBE = ROOT / "computations/reports/coble_658-class-orbit-probe.py"
TRANSCRIPT = ROOT / "computations/reports/coble_658-class-orbit-probe-run.txt"



def test_the_transcript_is_the_script_output():
    ns = {}
    exec(compile(PROBE.read_text(encoding="utf-8"), str(PROBE), "exec"), ns)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        ns["main"]()
    assert buf.getvalue() == TRANSCRIPT.read_text(encoding="utf-8")


def test_the_class_equality_is_verified():
    out = TRANSCRIPT.read_text(encoding="utf-8")
    assert "w = 2e~ + e~': square, divisibility            (0, 2)" in out
    assert "e~': square, divisibility                      (0, 2)" in out
    assert "(w/2) - (e~'/2) lies in T_En                   True" in out
    assert "e~' . k                                        0" in out


def test_the_transporter_is_found_and_verified():
    out = TRANSCRIPT.read_text(encoding="utf-8")
    assert "CERTIFICATE: the transvection with u = (-2, -2, -2, 1)" in out
    assert "carries e~' to --w, is integral True, an isometry True, acts trivially on A_{T_En} True" in out
    assert "and w . g(k) = 0 with g(k) of square -2" in out
    assert "verdict: the class of w = 2e~ + e~' IS in the image of Phi." in out


def test_the_class_reduction_is_recorded():
    text = (ROOT / "writing/coble/cusp-correspondence/enriques-to-coble-cusp-correspondence.md").read_text(encoding="utf-8")
    witness = next(line for line in text.splitlines() if r"\tilde w=2\tilde e+\tilde e'" in line)
    assert r"\tilde w/2-\tilde e'/2=\tilde e\in\ten" in witness
    assert "@thm:sterk-line-fibres" in witness
    assert "@thm:enriques-spinor-orbit-agreement" in witness
    assert r"same $\Gamma_\En$-orbit" in witness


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
