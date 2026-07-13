"""Oracle posets and combinatorial fixtures for specialization-order tests."""

from __future__ import annotations

from collections.abc import Iterable, Iterator
from itertools import combinations
from typing import TYPE_CHECKING, Protocol, cast

from sage.all import Graph, Poset

if TYPE_CHECKING:
    from dm_moduli_spike.objects.stratification import StratificationPoset


class _FaceComplex(Protocol):
    def face_iterator(self) -> Iterator[object]: ...


def stable_splits(n: int) -> tuple[frozenset[int], tuple[frozenset[int], ...]]:
    """Canonical representatives of stable splits of {1, ..., n}."""
    if n < 3:
        raise ValueError("Mbar_{0,n} is stable only for n >= 3")

    ground = frozenset(range(1, n + 1))
    splits = tuple(frozenset((1, *tail)) for size in range(2, n - 1) for tail in combinations(range(2, n + 1), size - 1))
    return ground, splits


def compatible_splits(left: frozenset[int], right: frozenset[int], ground: frozenset[int]) -> bool:
    """Whether two stable splits are pairwise compatible."""
    left_complement = ground - left
    right_complement = ground - right
    return any(
        len(intersection) == 0
        for intersection in (
            left & right,
            left & right_complement,
            left_complement & right,
            left_complement & right_complement,
        )
    )


def augmented_face_poset(simplicial_complex: _FaceComplex) -> Poset:
    """Face poset including the empty face."""
    faces = tuple(frozenset(cast(Iterable[int], simplex)) for simplex in simplicial_complex.face_iterator())
    return Poset((faces, lambda left, right: left.issubset(right)), facade=True)


def expected_M0n_specialization_poset(n: int) -> Poset:
    """Expected specialization poset for Mbar(0, n) via compatible split systems."""
    ground, splits = stable_splits(n)

    compatibility_graph = Graph()
    compatibility_graph.add_vertices(splits)
    compatibility_graph.add_edges((left, right) for left, right in combinations(splits, 2) if compatible_splits(left, right, ground))

    return augmented_face_poset(compatibility_graph.clique_complex())


def specialization_poset(g: int, n: int) -> StratificationPoset:
    """Convenience wrapper used throughout the regression suite."""
    from dm_moduli_spike import DMCompactificationModel

    return DMCompactificationModel(g, n).stratification(backend="pure-sage").specialization_poset()


BoundaryLabel = tuple[str, ...] | tuple[str, int, frozenset[int]]


def stable_pairs(max_genus: int = 3, max_markings: int = 5) -> tuple[tuple[int, int], ...]:
    pairs: list[tuple[int, int]] = []
    for g in range(max_genus + 1):
        for n in range(max_markings + 1):
            if 2 * g - 2 + n > 0:
                pairs.append((g, n))
    return tuple(pairs)


def expected_boundary_labels(g: int, n: int) -> set[BoundaryLabel]:
    """Arbarello-Cornalba codimension-one boundary types as abstract labels."""
    labels: set[BoundaryLabel] = set()
    if g >= 1:
        labels.add(("irr",))
    ground = frozenset(range(1, n + 1))
    seen: set[tuple[int, frozenset[int]]] = set()
    for a in range(g + 1):
        for size in range(n + 1):
            for subset in combinations(ground, size):
                a_set = frozenset(subset)
                if 2 * a - 1 + len(a_set) <= 0:
                    continue
                if 2 * (g - a) - 1 + (n - len(a_set)) <= 0:
                    continue
                b_set = ground - a_set
                b = g - a
                key = (a, a_set) if (a, a_set) <= (b, b_set) else (b, b_set)
                if key in seen:
                    continue
                seen.add(key)
                labels.add(("sep", key[0], key[1]))
    return labels


def boundary_label(curve_type, g: int, n: int) -> BoundaryLabel:
    """Classify a codimension-one stable graph by AC boundary type."""
    assert curve_type.codimension() == 1
    record = curve_type.canonical_representative()
    if record.num_vertices() == 1 and len(record.internal_edges()) == 1:
        flag, partner = record.internal_edges()[0]
        if record.flag_vertex[flag] == record.flag_vertex[partner]:
            return ("irr",)
    assert record.num_vertices() == 2
    genera = record.vertex_genera
    markings = tuple(frozenset(record.markings_at(vertex)) for vertex in range(2))
    edge = record.internal_edges()[0]
    left = record.flag_vertex[edge[0]]
    right = record.flag_vertex[edge[1]]
    assert left != right
    a = genera[0]
    a_set = markings[0]
    b_set = markings[1]
    if (genera[1], b_set) < (a, a_set):
        a, a_set = genera[1], b_set
    return ("sep", a, frozenset(a_set))


def expected_clutching_signature_irr(g: int, n: int) -> tuple[tuple[int, int], ...]:
    return ((g - 1, n + 2),)


def expected_clutching_signature_sep(g: int, n: int, a: int, marking_set: frozenset[int]) -> tuple[tuple[int, int], ...]:
    b = g - a
    b_set = frozenset(label for label in range(1, n + 1) if label not in marking_set)
    return (
        (a, len(marking_set) + 1),
        (b, len(b_set) + 1),
    )


def clutching_signature(stratum) -> tuple[tuple[int, int], ...]:
    factors = stratum.clutching_morphism().source_factors()
    return tuple(sorted((factor.genus(), factor.number_of_markings()) for factor in factors))


def classify_chan_m20(record) -> str:
    genera = record.vertex_genera
    num_vertices = record.num_vertices()
    num_edges = record.num_edges()
    loops = sum(1 for flag, partner in record.internal_edges() if record.flag_vertex[flag] == record.flag_vertex[partner])
    bridges = num_edges - loops

    if num_vertices == 1 and genera == (2,) and num_edges == 0:
        return "VII"
    if num_vertices == 1 and genera == (1,) and loops == 1 and bridges == 0:
        return "V"
    if num_vertices == 2 and genera == (1, 1) and bridges == 1 and loops == 0:
        return "VI"
    if num_vertices == 1 and genera == (0,) and loops == 2:
        return "III"
    if num_vertices == 2 and genera == (1, 0) and loops == 1 and bridges == 1:
        return "IV"
    if num_vertices == 2 and genera == (0, 0) and bridges == 3 and loops == 0:
        return "I"
    if num_vertices == 2 and genera == (0, 0) and loops == 2 and bridges == 1:
        return "II"
    raise AssertionError(f"graph does not match any Chan Figure 3 type: V={num_vertices} G={genera} E={num_edges} L={loops}")


CHAN_M20_COVERS: dict[str, tuple[str, ...]] = {
    "VII": ("V", "VI"),
    "V": ("III", "IV"),
    "VI": ("IV",),
    "III": ("I", "II"),
    "IV": ("II",),
}


def induced_edge_permutation_group(action):
    from sage.combinat.permutation import Permutation
    from sage.groups.perm_gps.permgroup import PermutationGroup

    edge_perms = action.on_edges()
    if not edge_perms:
        return PermutationGroup([()])
    degree = len(edge_perms[0])
    generators = [Permutation([image + 1 for image in perm]) for perm in edge_perms]
    return PermutationGroup(generators, domain=list(range(1, degree + 1)))


def chan_m13_curve_type(types):
    return types.from_vertices(
        genera=(0, 0),
        markings=((1, 2), (3,)),
        edges=((0, 1), (0, 1)),
    )
