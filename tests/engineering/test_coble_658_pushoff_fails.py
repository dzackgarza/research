"""Preserve the root computation while checking the corrected period-stack argument."""

from __future__ import annotations

import pathlib

from book_pages import replay_coble_probe

ROOT = pathlib.Path(__file__).resolve().parents[2]


def test_the_pushoff_failure_is_on_a_page():
    text = (ROOT / "writing/coble/lattices-and-moduli/lattices/monodromy-groups.md").read_text(encoding="utf-8")
    assert "complement of the locally finite root arrangement is path connected" in text
    assert "marked paths of @thm:gamma-co-is-the-stack-monodromy prove surjectivity" in text
    ledger = (ROOT / "writing/dissertation/GAPS.md").read_text(encoding="utf-8")
    assert "Countability does not imply nonclosedness" in ledger
    assert "distinct root lines upstairs need not be distinct divisors downstairs" in ledger


def test_the_family_is_verified():
    probe = ROOT / "computations/reports/coble_658-pushoff-fails-probe.py"
    transcript = (ROOT / "computations/reports/coble_658-pushoff-fails-probe-run.txt").read_text(encoding="utf-8")
    output = replay_coble_probe(probe)
    assert output == transcript
    assert "a =  1:  x_a^2 = -2   (e', f') coefficients (1, -1)" in transcript
    assert "a = 21:  x_a^2 = -2   (e', f') coefficients (1, -221)" in transcript
    assert "distinct lines among them: 11 of 11" in transcript
    assert "verdict: the lemma holds" in transcript


if __name__ == "__main__":
    for name, test in sorted(globals().copy().items()):
        if name.startswith("test_") and callable(test):
            test()
