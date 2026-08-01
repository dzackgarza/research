r"""The owned ``Sets()`` root and its four axioms.

The owned root sits over Sage's ``Sets()`` and reuses Sage's standard
``Finite`` and ``Infinite`` axioms; project-owned ``Countable`` and
``Uncountable`` enter Sage's global ``all_axioms`` registry through the
exact idempotent adapter below — the only Sage mutation this module
performs.

The axiom lattice is mathematical fact: ``Finite`` refines ``Countable``
(every finite set receives the enumeration contract), ``Uncountable``
refines ``Infinite``, ``Countable`` and ``Uncountable`` are disjoint, and
countably-infinite is the join ``Sets().Countable().Infinite()``, never a
new named root. Membership is opt-in-with-trust: ``Countable`` forces the
executable witness suite (exhaustive duplicate-free iteration, integer
indexing, reverse lookup) through Sage ``abstract_method`` obligations;
``Uncountable`` is trusted placement carrying uniform consequences and no
enumeration obligation. Generic infinite-set consequences (``is_finite``,
``cardinality() == +Infinity``) are inherited from Sage's ``Infinite``
axiom through the join and are never reimplemented here.
"""

from __future__ import annotations

from collections.abc import Iterator
from typing import TYPE_CHECKING, cast

from sage.categories.category import Category
from sage.categories.category_with_axiom import CategoryWithAxiom, all_axioms
from sage.categories.posets import Posets as SagePosets
from sage.categories.sets_cat import Sets as SageSets
from sage.structure.parent import Parent as SageParent

from .functors import CatObject

if TYPE_CHECKING:
    # Sage's abstract_method ships untyped; for type-checking use
    # abc.abstractmethod (typed, and permits the empty abstract bodies
    # below). Runtime uses Sage's.
    from abc import abstractmethod as abstract_method

    from .cardinals import Cardinal
else:
    from sage.misc.abstract_method import abstract_method

_SET_AXIOMS = ("Countable", "Uncountable", "PartiallyOrdered", "TotallyOrdered")


def register_set_axioms() -> None:
    r"""Register exactly ``Countable`` and ``Uncountable`` in Sage's global
    axiom registry. Idempotent: after the first registration, repeated calls
    leave the registry unchanged."""
    for axiom_name in _SET_AXIOMS:
        if axiom_name not in all_axioms:
            all_axioms.add(axiom_name)
    assert all(axiom_name in all_axioms for axiom_name in _SET_AXIOMS)


register_set_axioms()


class CountabilitySubcategoryMethods:
    r"""The ``Countable``/``Uncountable`` axiom requests with their
    disjointness guards. Shared by the owned ``Sets()`` root and by every
    owned structured root whose objects carry set axioms (magmas, additive
    magmas, and their descendants)."""

    # Runtime Sage mixes this class into every subcategory, so ``self``
    # is a Category there; the casts state that fact for the checker.
    def Countable(self) -> Category:
        r"""Objects whose underlying set has a chosen computable,
        exhaustive, duplicate-free enumeration."""
        category = cast(Category, self)
        assert "Uncountable" not in category.axioms(), "Countable and Uncountable are disjoint"
        return category._with_axiom("Countable")

    def Uncountable(self) -> Category:
        r"""Objects whose underlying set is beyond every enumeration, by
        trusted declaration. (The reverse contradiction, ``Uncountable``
        then ``Finite``, is refused by Sage's native finite/infinite
        incompatibility because ``Uncountable`` implies ``Infinite``.)"""
        category = cast(Category, self)
        assert "Countable" not in category.axioms(), "Countable and Uncountable are disjoint"
        return category._with_axiom("Uncountable")

    def PartiallyOrdered(self) -> Category:
        r"""Objects equipped with a chosen partial order."""
        return cast(Category, self)._with_axiom("PartiallyOrdered")

    def TotallyOrdered(self) -> Category:
        r"""Objects equipped with a chosen total order."""
        return cast(Category, self)._with_axiom("TotallyOrdered")


class Sets(CatObject, Category):
    r"""The owned category of sets: declaration owner of the generic
    meanings of cardinality, finiteness, infinitude, countability,
    uncountability, enumeration, indexing, reverse lookup, and transported
    order."""

    def super_categories(self) -> list[Category]:
        return [SageSets()]

    if TYPE_CHECKING:
        # Typed axiom navigation: at runtime Sage synthesizes these from
        # SubcategoryMethods; the axiom tree is closed under its own axioms.
        # The class-attribute wiring at the bottom of this module is Sage's
        # class-resolution shortcut and is runtime-only.
        def Countable(self) -> Sets: ...
        def Uncountable(self) -> Sets: ...
        def PartiallyOrdered(self) -> Sets: ...
        def TotallyOrdered(self) -> Sets: ...
        def Finite(self) -> Sets: ...
        def Infinite(self) -> Sets: ...
        def Facade(self) -> Sets: ...
        # Sage synthesizes the construction category from the Sage Sets
        # SubcategoryMethods (covariant-construction machinery), for every
        # subcategory of Sets; not an axiom, so it does not return Sets.
        def CartesianProducts(self) -> Category: ...

    SubcategoryMethods = CountabilitySubcategoryMethods

    class ParentMethods:
        @abstract_method
        def cardinality(self) -> Cardinal:
            r"""The cardinality of this set, supplied by its placement or
            concrete construction."""

        @abstract_method
        def is_countable(self) -> bool:
            r"""Whether this set admits an enumeration; determined by the
            ``Countable``/``Uncountable`` placement, abstract when neither
            axiom determines it."""

        @abstract_method
        def is_uncountable(self) -> bool:
            r"""Whether this set is beyond every enumeration; determined by
            the placement, abstract when undetermined."""

        @abstract_method
        def is_partially_ordered(self) -> bool:
            r"""Whether this set has a chosen partial order."""

        @abstract_method
        def is_totally_ordered(self) -> bool:
            r"""Whether this set has a chosen total order."""


class FiniteSets(CatObject, CategoryWithAxiom):
    r"""Finite sets: Sage's standard axiom, plus the owned refinement that
    finiteness implies the countable enumeration contract."""

    _base_category_class_and_axiom = (Sets, "Finite")

    def extra_super_categories(self) -> list[Category]:
        return [cast("Sets", self.base_category()).Countable()]

    class ParentMethods:
        def equal_as_sets(self, other: object) -> bool:
            r"""Whether two finite parents have the same elements."""
            return (
                self is other
                or (
                    isinstance(other, SageParent)
                    and other in Sets().Finite()
                    and self.cardinality() == other.cardinality()
                    and all(element in other for element in self)
                )
            )

        def __len__(self) -> int:
            card = self.cardinality()
            return int(card.finite_value() if hasattr(card, "finite_value") else card)

        def cardinality(self) -> Cardinal:
            r"""The exact count, by materializing the chosen enumeration —
            finite sets own the termination-dependent implementation,
            constructed from the witness suite."""
            from collections.abc import Iterable

            from sage.rings.integer_ring import ZZ

            from .cardinals import Cardinal

            members = cast(Iterable[object], self)
            return Cardinal(ZZ(sum(1 for _ in members)))


class InfiniteSets(CatObject, CategoryWithAxiom):
    r"""Infinite sets: Sage's standard axiom supplies the uniform
    consequences (``is_finite() == False``, ``cardinality() == +Infinity``)
    through the join; nothing is reimplemented here."""

    _base_category_class_and_axiom = (Sets, "Infinite")


class PartiallyOrderedSets(CatObject, CategoryWithAxiom):
    r"""Sets equipped with a chosen partial order."""

    _base_category_class_and_axiom = (Sets, "PartiallyOrdered")

    def extra_super_categories(self) -> list[Category]:
        return [SagePosets()]

    class ParentMethods:
        def is_partially_ordered(self) -> bool:
            return True


class TotallyOrderedSets(CatObject, CategoryWithAxiom):
    r"""Sets equipped with a chosen total order."""

    _base_category_class_and_axiom = (Sets, "TotallyOrdered")

    def extra_super_categories(self) -> list[Category]:
        return [cast("Sets", self.base_category()).PartiallyOrdered()]

    class ParentMethods:
        def __eq__(self, other: object) -> bool:
            if self is other:
                return True
            if (
                not isinstance(other, SageParent)
                or other not in Sets().TotallyOrdered()
                or self not in Sets().Finite()
                or other not in Sets().Finite()
                or not FiniteSets.ParentMethods.equal_as_sets(self, other)
            ):
                return False
            return all(
                self.le(left, right) == other.le(left, right)
                for left in self
                for right in self
            )

        def __hash__(self) -> int:
            if self not in Sets().Finite():
                return object.__hash__(self)
            members = frozenset(self)
            relation = frozenset(
                (left, right)
                for left in members
                for right in members
                if self.le(left, right)
            )
            return hash((members, relation))

        def is_partially_ordered(self) -> bool:
            return True

        def is_totally_ordered(self) -> bool:
            return True


class CountableSets(CatObject, CategoryWithAxiom):
    r"""Countable sets: membership forces the executable witness suite.

    The owned notion is countability with a chosen enumeration; Sage's
    ``EnumeratedSets`` is ADAPTER machinery only ("enumerated" is a
    Sage-side word, not owned vocabulary), refined here so Sage's solved
    construction machinery (fair Cartesian-product iteration, disjoint
    unions) consumes owned countable sets natively. The owned public
    meanings remain ``iter(X)``, ``X[n]``, and ``X.index(x)``."""

    _base_category_class_and_axiom = (Sets, "Countable")

    def extra_super_categories(self) -> list[Category]:
        from sage.categories.enumerated_sets import EnumeratedSets

        return [EnumeratedSets(), cast("Sets", self.base_category()).TotallyOrdered()]

    class ParentMethods:
        # The enumeration is the sole abstract witness obligation: indexing,
        # reverse lookup, and the injection into the naturals are all
        # constructed from it (generic first-owner implementations below,
        # overridable by exact formulas).
        @abstract_method
        def __iter__(self) -> Iterator[object]:
            r"""A chosen computable, exhaustive, duplicate-free enumeration
            of this set."""

        def __getitem__(self, n: int | slice) -> object:
            r"""The ``n``-th element or slice of the chosen enumeration."""
            if isinstance(n, slice):
                return tuple(list(self)[n])
            assert n >= 0, f"enumeration indices are nonnegative; found {n}"
            for position, element in enumerate(self):
                if position == n:
                    return element
            assert False, f"index {n} exceeds the enumeration of {self}"


        def index(self, element: object) -> int:
            r"""Reverse lookup in the chosen enumeration: terminates for
            members and satisfies ``X[X.index(x)] == x``. No termination
            promise for a nonmember of an infinite parent."""
            for position, candidate in enumerate(self):
                if candidate == element:
                    return position
            assert False, f"{element} is not in the enumeration of {self}"

        def le(self, left: object, right: object) -> bool:
            r"""The total order transported from the chosen enumeration."""
            return self.index(left) <= self.index(right)

        def enumeration_injection(self) -> object:
            r"""The monomorphism into the SET of nonnegative integers
            realized by the chosen enumeration, ``x -> index(x)``, as an
            element of the actual homset — the constructed effective
            witness of countability. (The codomain is the underlying set of
            the naturals: the injection is a set map, so it forgets the
            semiring structure of its codomain.)"""
            from sage.categories.homset import Hom
            from sage.categories.morphism import SetMorphism

            from .fundamental_sets import NonNegativeIntegers
            from .underlying_sets import UnderlyingSet

            target = UnderlyingSet(NonNegativeIntegers())
            homset = Hom(self, target, SageSets())
            # target[n] IS the natural number n (identity enumeration),
            # already normalized into the host parent.
            return SetMorphism(homset, lambda element: target[self.index(element)])

        def is_countable(self) -> bool:
            return True

        def is_uncountable(self) -> bool:
            return False


class CountablyInfiniteSets(CatObject, CategoryWithAxiom):
    r"""Countably infinite sets — the join ``Sets().Countable().Infinite()``,
    never a new named root. Owns the exact cardinal: ``aleph_0``."""

    _base_category_class_and_axiom = (CountableSets, "Infinite")

    class ParentMethods:
        def cardinality(self) -> Cardinal:
            r"""``aleph_0``, exactly — not Sage's countable-blind
            ``+Infinity`` (to which it compares equal)."""
            from .cardinals import aleph0

            return aleph0


class UncountableSets(CatObject, CategoryWithAxiom):
    r"""Uncountable sets: trusted placement, uniform consequences, and in
    particular infinite."""

    _base_category_class_and_axiom = (Sets, "Uncountable")

    def extra_super_categories(self) -> list[Category]:
        return [cast("Sets", self.base_category()).Infinite()]

    class ParentMethods:
        def is_partially_ordered(self) -> bool:
            return False

        def is_totally_ordered(self) -> bool:
            return False

        def is_countable(self) -> bool:
            return False

        def is_uncountable(self) -> bool:
            return True

        def cardinality(self) -> Cardinal:
            r"""The continuum, ``2^aleph_0``: exact for every uncountable
            object constructible in this graph (see ``objects/cardinals``)."""
            from .cardinals import continuum

            return continuum


if not TYPE_CHECKING:
    # Sage's class-resolution shortcut: the axiom category class must be
    # reachable as `<BaseCategory>.<Axiom>` for `_base_category_class_and_axiom`
    # to resolve. Runtime-only wiring; the typed surface of these names is the
    # axiom-navigation method declarations on the category class above.
    Sets.Finite = FiniteSets
    Sets.Infinite = InfiniteSets
    Sets.Countable = CountableSets
    Sets.Uncountable = UncountableSets
    Sets.PartiallyOrdered = PartiallyOrderedSets
    Sets.TotallyOrdered = TotallyOrderedSets
    CountableSets.Infinite = CountablyInfiniteSets
