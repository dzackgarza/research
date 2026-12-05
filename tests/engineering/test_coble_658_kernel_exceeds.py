"""Check the reflection computation and its relation to the stable positive group."""

from __future__ import annotations

import contextlib
import io
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
PROBE = ROOT / "computations/reports/coble_658-kernel-exceeds-short-roots-probe.py"
TRANSCRIPT = ROOT / "computations/reports/coble_658-kernel-exceeds-short-roots-probe-run.txt"


def test_the_transcript_is_the_script_output():
    ns = {}
    exec(compile(PROBE.read_text(encoding="utf-8"), str(PROBE), "exec"), ns)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        ns["main"]()
    assert buf.getvalue() == TRANSCRIPT.read_text(encoding="utf-8")


def test_the_summand_reflection_is_in_the_kernel_and_outside_o_plus():
    out = TRANSCRIPT.read_text(encoding="utf-8")
    assert "the reflection s_h in the <2> summand: h^2 = 2" in out
    assert "integral True   isometry True   acts trivially on A_{T_Co} True" in out
    assert "spinor norm [-h^2/2] = [-1], the class -1: so s_h is NOT in O^+(T_Co)" in out


def test_the_short_root_reflections_are_inside_o_plus():
    out = TRANSCRIPT.read_text(encoding="utf-8")
    assert "reflections in (-2)-vectors checked" in out and "47" in out
    assert "all integral, isometric, and trivial on A_{T_Co}; spinor norm [-(-2)/2] = [1], so in O^+" in out


def test_the_consequence_is_stated():
    out = TRANSCRIPT.read_text(encoding="utf-8")
    assert "item 1e is" in out
    assert "Gamma_Co <= O~+(T_Co) = ker(rho) cap O^+" in out
    assert "@qst:gamma-co-generators" in out


def test_the_kernel_exceeds_record_is_on_a_page():
    text = (ROOT / "writing/dissertation/GAPS.md").read_text(encoding="utf-8")
    assert "@prop:kernel-exceeds-short-roots" in text
    assert "47 short-root reflections" in text
    assert "positive summand reflection reverses the period component" in text


if __name__ == "__main__":
    for name, test in sorted(globals().copy().items()):
        if name.startswith("test_") and callable(test):
            test()
