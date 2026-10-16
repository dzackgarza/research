r"""OSCAR routes through ``sage-julia-bridge``, run against the real engine.

Each test asks the owned lattice surface for an operation whose only
realization is OSCAR/Hecke, so the whole route is exercised: owned tensors
cross the bridge codec, OSCAR computes, and the result is crossed back into
owned isometries, subgroups and lattices.  When the bridge or its Julia
project is not provisioned, the capability registry refuses with the
provisioning remedy; nothing here substitutes another engine.
"""

from dzack_research.preamble.all import *


def test_primitive_embedding_of_a1_into_the_even_unimodular_lattice_of_rank_8() -> None:
    # II_{8,0} is E8, the unique even unimodular positive definite lattice
    # of rank 8 (Serre, A Course in Arithmetic, Ch. V §2.3), with 240 roots
    # (Conway--Sloane, SPLAG, Ch. 4 §8.1).
    a1 = Lattices(ZZ)([[2]])

    embedding = a1.embed_in_even_unimodular(8, 0)
    target = embedding.codomain()

    assert embedding.domain() is a1
    assert embedding.is_primitive()
    assert target.module_rank() == 8
    assert target.determinant() == 1
    assert target.is_even()
    assert target.is_positive_definite()
    assert target.vectors_of_square(2).cardinality() == 240
    root = a1.module_generators()[0]
    assert embedding(root).q() == root.q()
