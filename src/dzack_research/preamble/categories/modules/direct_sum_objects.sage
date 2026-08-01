r"""Direct sums as biproducts in \(R\)-Mod.

A direct sum is the biproduct of its summands. The underlying module is
refined into ``DirectSum((X_i)_i)`` carrying its projections and injections;
the wrapper-parent approach is retired in favour of refining the module.

The helpers ``_direct_sum_assignment_pairs`` and
``_expand_direct_sum_hom_dict`` translate summand-level assignments into
generator-image pairs for the framed-module morphism constructor.
"""

from sage.structure.element import Element
from sage.structure.parent import Parent


def _direct_sum_assignment_pairs(source: Parent, target: Parent | Element) -> tuple[tuple[Element, Element], ...]:
    r"""Expand one declared summand assignment into generator-image pairs."""
    source_is_subobject = any(
        isinstance(c, SubobjectCategory)
        for c in source.category().all_super_categories()
    )
    target_is_subobject = isinstance(target, Parent) and any(
        isinstance(c, SubobjectCategory)
        for c in target.category().all_super_categories()
    )
    match source_is_subobject, target_is_subobject, target:
        case True, True, _:
            source_images = source.embedded_gens()
            target_images = target.embedded_gens()
        case True, False, list() | tuple():
            source_images = source.embedded_gens()
            target_images = tuple(target)
        case True, False, _:
            source_images = source.embedded_gens()
            assert len(source_images) == 1, (
                "one target element requires a rank-one source"
            )
            target_images = (target,)
        case False, True, _:
            assert target.rank() == 1, (
                "a target subobject must have rank one"
            )
            return ((source, target.embedded_gens()[0]),)
        case False, False, list() | tuple():
            raise TypeError(
                "a list of target images requires a source subobject"
            )
        case False, False, _:
            return ((source, target),)

    assert len(source_images) == len(target_images), (
        "source and target image counts differ"
    )
    return tuple(zip(source_images, target_images, strict=True))


def _expand_direct_sum_hom_dict(domain: Parent, mapping: dict[Parent, Parent | Element]) -> list[Element]:
    r"""Expand a summand-level assignment to the domain's framing labels."""
    images: dict[Element, Element] = dict(
        pair
        for source, target in mapping.items()
        for pair in _direct_sum_assignment_pairs(source, target)
    )
    return [images[generator] for generator in domain.gens()]