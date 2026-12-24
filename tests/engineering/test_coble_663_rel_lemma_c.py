"""Guards for the research#663 (REL) records: Lemma C and the odd-local perfection input."""

import hashlib
import itertools
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import pytest

FOLDER = Path(__file__).resolve().parents[2] / "computations/reports"


def test_the_reflection_group_fills_both_layers_modulo_eight():
    """Lemma C modulo 8: layers 55 and 54, with -id and the sign of the positive plane inside.

    The reflections in the norm -1 vectors of B = I_{2,9} with entries in {-1, 0, 1} and at most
    five nonzero entries already give the image; the reflection in e_0, of norm +1, stays outside.
    """
    gram = np.diag([1, 1] + [-1] * 9)
    one = np.eye(11, dtype=np.int64)
    pivots, pending = {}, []

    def inverse(g):
        return gram @ g.T @ gram % 8

    def sift(g):
        for level in (2, 4):
            while True:
                bits = np.flatnonzero(((g - one) // level % 2).ravel())
                if not bits.size:
                    break
                key = level, int(bits[-1])
                if key not in pivots:
                    return key, g
                g = g @ inverse(pivots[key]) % 8
        return None, g

    def admit(g):
        key, g = sift(g % 8)
        if key:
            pivots[key] = g
            pending.append(g)

    for support in itertools.chain.from_iterable(itertools.combinations(range(11), n) for n in (1, 3, 5)):
        if sum(gram[i, i] for i in support) != -1:
            continue
        for signs in itertools.product((1, -1), repeat=len(support) - 1):
            v = np.zeros(11, dtype=np.int64)
            v[list(support)] = (1, *signs)
            admit(one + 2 * np.outer(v, v @ gram))
    for g in pending:
        admit(g @ g)
        for h in list(pivots.values()):
            admit(g @ h % 8 @ inverse(g) % 8 @ inverse(h))
    assert [sum(key[0] == level for key in pivots) for level in (2, 4)] == [55, 54]
    assert sift(-one % 8)[0] is None
    assert sift(np.diag([-1, -1] + [1] * 9) % 8)[0] is None
    assert sift(np.diag([-1] + [1] * 10) % 8)[0] is not None


def test_the_adjoint_coinvariants_vanish_at_the_prime_three():
    """The smallest odd prime: the differences Ad(g)A - A span all 55 dimensions of so_11(F_3)."""
    from sage.all import GF, ZZ, identity_matrix, matrix, span, vector

    generators = json.loads((FOLDER / "coble_kernel_fifty_six_congruence_generators.json").read_text())["generators"]
    change = matrix(ZZ, json.loads(
        (FOLDER / "coble_singular_integral_representatives.json").read_text())["standard_to_diagonal"])
    one = identity_matrix(ZZ, 11)
    unipotents = [g for g in (matrix(ZZ, row["matrix_standard"]) for row in generators) if (g - one) ** 3 == 0]
    assert len(unipotents) == 46
    finite = [matrix(GF(3), change * g * change.inverse()) for g in unipotents]
    differences = []
    for i, j in itertools.combinations(range(11), 2):
        element = matrix(GF(3), 11, 11)
        element[i, j] = 1
        element[j, i] = -(-1 if i < 2 else 1) * (-1 if j < 2 else 1)
        differences += [vector(GF(3), (g * element * g.inverse() - element).list()) for g in finite]
    assert span(GF(3), differences).dimension() == 55


def test_coble_663_rel_lemma_c_record():
    artifact = FOLDER / "coble_663-rel-lemma-c.json"
    data = json.loads(artifact.read_bytes())
    assert data["schema"] == "coble-663-rel-lemma-c-v1"
    assert data["script_sha256"] == hashlib.sha256(
        (FOLDER / "coble_663-rel-lemma-c.py").read_bytes()
    ).hexdigest()
    assert data["lattice"]["T_co_is_B_twice"] is True
    assert data["lattice"]["B_determinant"] == -1
    assert data["lattice"]["T_co_determinant"] == -2048
    assert data["generators"]["norm_minus_one_vectors_entries_in_minus_one_zero_one"] == 3282
    assert data["generators"]["distinct_reflections"] == 1641
    assert data["images"]["dim_so_11_f2"] == 55
    assert data["images"]["mod_8"]["layer_dimensions"] == [55, 54]
    assert data["images"]["mod_16"]["layer_dimensions"] == [55, 54, 55]
    assert data["membership_mod_16"] == {
        "delta_E8": True, "minus_id": True, "epsilon_prime": True,
    }
    assert data["controls"]["positive_kernel_fifty_five_generators_layer_dimensions"] == [55, 54, 55]
    assert data["controls"]["reflection_in_e0_in_subgroup_mod_16"] is False
    assert data["controls"]["eps_diag_minus_one_minus_one_in_subgroup_mod_16"] is True


@pytest.mark.hard_computation(push_case="test_the_reflection_group_fills_both_layers_modulo_eight")
def test_coble_663_rel_lemma_c_record_reproduces_from_its_script():
    """Recompute the record; the push case pins the script and the input that determine it."""
    artifact = FOLDER / "coble_663-rel-lemma-c.json"
    before = artifact.read_bytes()
    subprocess.run(
        [sys.executable, str(FOLDER / "coble_663-rel-lemma-c.py")],
        cwd=FOLDER.parents[1], check=True,
    )
    assert artifact.read_bytes() == before


def test_coble_663_rel_odd_local_perfection_record():
    artifact = FOLDER / "coble_663-rel-odd-local-perfection.json"
    data = json.loads(artifact.read_bytes())
    assert data["schema"] == "coble-663-rel-odd-local-perfection-v1"
    assert data["script_sha256"] == hashlib.sha256(
        (FOLDER / "coble_663-rel-odd-local-perfection.py").read_bytes()
    ).hexdigest()
    assert data["source_sha256"] == hashlib.sha256(
        (FOLDER / "coble_kernel_fifty_six_congruence_generators.json").read_bytes()
    ).hexdigest()
    assert data["unipotent_count"] == 46
    assert [row["prime"] for row in data["records"]] == [3, 5, 7, 11, 13]
    assert all(row["adjoint_commutator_rank"] == 55 for row in data["records"])


@pytest.mark.hard_computation(push_case="test_the_adjoint_coinvariants_vanish_at_the_prime_three")
def test_coble_663_rel_odd_local_perfection_record_reproduces_from_its_script():
    """Recompute the record; the push case pins the script and the input that determine it."""
    artifact = FOLDER / "coble_663-rel-odd-local-perfection.json"
    before = artifact.read_bytes()
    subprocess.run(
        [sys.executable, str(FOLDER / "coble_663-rel-odd-local-perfection.py")],
        cwd=FOLDER.parents[1], check=True,
    )
    assert artifact.read_bytes() == before
