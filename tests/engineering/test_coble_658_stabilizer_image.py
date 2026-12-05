"""The recorded witness for the stable cusp image (research#658).

The exact transvection and sign correction are checked against the original
computation. The cusp page now decides the witness by its divided class and
the stable orbit theorem; no additional stabilizer-image hypothesis is needed.
"""

from __future__ import annotations

import contextlib
import io
import pathlib



ROOT = pathlib.Path(__file__).resolve().parents[2]
PAGE = ROOT / "writing/coble/cusp-correspondence/enriques-to-coble-cusp-correspondence.md"
PROBE = ROOT / "computations/reports/coble_658-stabilizer-image-probe.py"
TRANSCRIPT = ROOT / "computations/reports/coble_658-stabilizer-image-probe-run.txt"




def test_the_transcript_is_the_script_output():
    ns = {}
    exec(compile(PROBE.read_text(encoding="utf-8"), str(PROBE), "exec"), ns)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        ns["main"]()
    assert buf.getvalue() == TRANSCRIPT.read_text(encoding="utf-8")


def test_the_witness_and_the_transporter():
    out = TRANSCRIPT.read_text(encoding="utf-8")
    assert "k = e~ - f~   square -2   delta = k + f~'   square -2   w = 2e~ + e~'   square 0" in out
    assert "w . delta = 0   (the witness's cheap test)" in out
    assert "integral True   isometry True   determinant 1   tau(k) = delta True" in out
    assert "discriminant action trivial: True  (so tau lies in ker(rho_{T_En}))" in out


def test_every_elementary_transporter_lies_in_the_discriminant_kernel():
    out = TRANSCRIPT.read_text(encoding="utf-8")
    assert "elementary transvections realising k |-> delta found: 28" in out
    assert "of those with trivial discriminant action: 28" in out


def test_the_sign_is_absorbed():
    out = TRANSCRIPT.read_text(encoding="utf-8")
    assert "the sign: h = -3e~ - 3f~ + 3f~', square 18" in out
    assert "h . w = 0   h . delta = 0" in out
    assert "reflection s_h: integral True   isometry True   discriminant action trivial True" in out
    assert "s_h fixes w True   fixes delta True" in out


def test_the_reduction_and_its_printed_source_are_stated():
    out = TRANSCRIPT.read_text(encoding="utf-8")
    assert "AEGS25, printed p. 587" in PROBE.read_text(encoding="utf-8")
    assert "Namikawa" in PROBE.read_text(encoding="utf-8")
    assert "verdict: the class of w = 2e~ + e~' IS in the image of Phi." in out


def test_the_witness_class_is_recorded():
    text = PAGE.read_text(encoding="utf-8")
    witness = next(line for line in text.splitlines() if r"\tilde w=2\tilde e+\tilde e'" in line)
    assert r"\eta(e')=\tilde e'" in witness
    assert r"the stable orbit of $\tilde w$ is in the image of $\Phi$" in witness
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
