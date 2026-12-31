"""Exact discriminant census and its application to research#658.

The historical bounded enumeration is reproduced without modification. The
current proof identifies every nonzero isotropic class with a primitive Coble
image, which is orthogonal to the fixed root, rather than relying on the
bounded search or assuming root transitivity.
"""

from __future__ import annotations

import pathlib
import sys
from itertools import product

import pytest
from book_pages import replay_coble_probe, run_standalone_checks

ROOT = pathlib.Path(__file__).resolve().parents[2]

# The Cartan matrix of E8: u.u = 2 sum u_i^2 - 2 sum over the edges.
E8_EDGES = ((0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (2, 7))


def _e8(u, v):
    return 2 * sum(map(int.__mul__, u, v)) - sum(u[i] * v[j] + u[j] * v[i] for i, j in E8_EDGES)

PROBE = ROOT / "computations/reports/coble_658-image-census-probe.py"
TRANSCRIPT = ROOT / "computations/reports/coble_658-image-census-probe-run.txt"


def test_every_isotropic_class_has_a_representative_orthogonal_to_one_root():
    """T_En = U + U(2) + E8(-2): twice a class is b e' + c f' + u, orthogonal to the root e - f of U."""
    def pairing(x, y):
        return (x[0] * y[1] + x[1] * y[0] + 2 * (x[2] * y[3] + x[3] * y[2])
                - 2 * _e8(x[4:], y[4:]))

    root = (1, -1) + (0,) * 10
    assert pairing(root, root) == -2
    representatives = [(0, 0) + v for v in product((0, 1), repeat=10) if any(v)]
    # The class of v/2 has q = v.v/4 modulo 2.
    isotropic = [v for v in representatives if pairing(v, v) % 8 == 0]
    assert len(isotropic) == 527
    assert all(pairing(v, root) == 0 for v in isotropic)


@pytest.mark.hard_computation(push_case="test_every_isotropic_class_has_a_representative_orthogonal_to_one_root")
def test_the_transcript_is_the_script_output():
    output = replay_coble_probe(PROBE)
    assert output == TRANSCRIPT.read_text(encoding="utf-8")


def test_the_counts_are_the_lattices_counts():
    out = TRANSCRIPT.read_text(encoding="utf-8")
    assert "classes of A_{T_En}: 1024 (want 1024, the determinant 2^10)" in out
    assert "nonzero isotropic classes: 527" in out
    assert "(-2)-vectors enumerated (bounded box): 3870" in out


def test_the_census_is_total_and_the_bound_is_stated():
    out = TRANSCRIPT.read_text(encoding="utf-8")
    assert "with a representative orthogonal to one of them: 527 of 527" in out
    assert "The remaining 0 are not excluded" in out
    assert "tests orthogonality to a (-2)-vector inside a bounded box, and nothing beyond it" in out


def test_the_census_is_recorded_on_a_page():
    text = (ROOT / "writing/coble/cusp-correspondence/enriques-to-coble-cusp-correspondence.md").read_text(encoding="utf-8")
    assert "#prop:cusp-map-surjective-on-classes" in text
    assert "computations/reports/coble_658-image-census-probe-run.txt" in text
    assert r"every one of the $527$ nonzero isotropic classes of $A_{\ten}$" in text
    assert r"representative $\eta(v)$ orthogonal to the fixed $(-2)$-root $k$" in text


def _run_all() -> int:
    return run_standalone_checks(sys.modules[__name__])


if __name__ == "__main__":
    raise SystemExit(1 if _run_all() else 0)
