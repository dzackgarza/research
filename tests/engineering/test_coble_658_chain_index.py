"""Check the completeness of the historical #658 report index and its archived verdicts."""

from __future__ import annotations

import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
REPORTS = ROOT / "computations/reports"

CHAIN = [
    ("coble_658-gamma-co-discriminant-probe-run.txt", "verdict: undecided"),
    ("coble_658-nodal-pair-refutation-probe-run.txt", "verdict: item 1e is FALSE."),
    ("coble_658-pointwise-criterion-probe-run.txt", "An isometry fixing S_Co pointwise acts trivially on A_{T_Co}"),
    ("coble_658-source-census-probe-run.txt", "verdict: no source held in tmp/sources states the monodromy group"),
    ("coble_658-ten-transitivity-probe-run.txt", "verdict: the transitivity shortcut for item 1f is REFUTED."),
    ("coble_658-meridian-lemma-probe-run.txt", "verdict: the meridian lemma is PROVED"),
    ("coble_658-reflective-generation-probe-run.txt", "verdict: item 1e holds for every subgroup"),
    ("coble_658-cusp-parabolic-probe-run.txt", "verdict: every kind of monodromy element"),
    ("coble_658-kernel-exceeds-short-roots-probe-run.txt", "consequence: ker(rho_{T_Co}) strictly contains"),
    ("coble_658-isotropic-separates-probe-run.txt", "verdict: the lemma holds"),
    ("coble_658-index-narrowing-probe-run.txt", "verdict: the lemma holds"),
    ("coble_658-equivalent-forms-probe-run.txt", "verdict: the lemma holds"),
    ("coble_658-dichotomy-probe-run.txt", "verdict: the dichotomy holds"),
    ("coble_658-forward-half-probe-run.txt", "verdict: the lemma holds"),
    ("coble_658-conditional-corollary-probe-run.txt", "verdict: the corollary holds"),
    ("coble_658-polarized-containment-probe-run.txt", "verdict: the lemma holds"),
    ("coble_658-polarized-not-kernel-probe-run.txt", "verdict: the discriminant kernel is strictly smaller"),
    ("coble_658-meridians-do-not-generate-probe-run.txt", "verdict: REFUTED"),
    ("coble_658-pushoff-fails-probe-run.txt", "verdict: the lemma holds"),
    ("coble_658-enriques-monodromy-gap-probe-run.txt", "verdict: REFUTED"),
    ("coble_658-induces-tension-probe-run.txt", "verdict: REFUTED as stated"),
    ("coble_658-strong-reading-false-probe-run.txt", "verdict: REFUTED"),
    ("coble_658-image-witness-probe-run.txt", "the (-2)-vectors of T_En are infinite in number"),
    ("coble_658-stabilizer-image-probe-run.txt", "verdict: the class of w = 2e~ + e~' IS in the image of Phi."),
    ("coble_658-class-orbit-probe-run.txt", "verdict: the class of w = 2e~ + e~' IS in the image of Phi."),
    ("coble_658-two-step-transporter-probe-run.txt", "verdict: undecided -- no certificate"),
    ("coble_658-image-census-probe-run.txt", "527 of 527"),
    ("coble_658-class-surjectivity-probe-run.txt", "verdict: the lemma holds"),
]


def test_every_transcript_is_present_with_its_verdict():
    missing = []
    for name, needle in CHAIN:
        path = REPORTS / name
        if not path.is_file():
            missing.append("%s: absent" % name)
            continue
        if needle not in path.read_text(encoding="utf-8"):
            missing.append("%s: verdict line absent" % name)
        if not (REPORTS / name.replace("-run.txt", ".py")).is_file():
            missing.append("%s: script absent" % name)
    assert not missing, missing


def test_the_index_covers_every_probe_on_main():
    scripts = {p.name for p in REPORTS.glob("coble_658-*.py")}
    indexed = {name.replace("-run.txt", ".py") for name, _ in CHAIN}
    assert not (scripts - indexed), "unindexed probes: %s" % sorted(scripts - indexed)


def test_the_chain_index_is_in_the_book():
    text = (ROOT / "writing/dissertation/GAPS.md").read_text(encoding="utf-8")
    missing = [name for name, _ in CHAIN if name.removesuffix("-run.txt") not in text]
    assert not missing, missing


if __name__ == "__main__":
    for name, test in sorted(globals().copy().items()):
        if name.startswith("test_") and callable(test):
            test()
