"""Check the scope and record of the historical source census."""

from __future__ import annotations

import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]


def test_the_probe_and_its_transcript_are_present():
    probe = ROOT / "computations/reports/coble_658-source-census-probe.py"
    transcript = ROOT / "computations/reports/coble_658-source-census-probe-run.txt"
    assert probe.is_file() and transcript.is_file()
    text = transcript.read_text(encoding="utf-8")
    assert "sources scanned" in text
    assert "verdict:" in text


def test_the_census_is_on_a_page():
    text = (ROOT / "writing/dissertation/GAPS.md").read_text(encoding="utf-8")
    assert "41 files in `tmp/sources`" in text
    assert "zero candidate monodromy statements" in text
    assert "not a proof of absence from the literature" in text


if __name__ == "__main__":
    for name, test in sorted(globals().copy().items()):
        if name.startswith("test_") and callable(test):
            test()
