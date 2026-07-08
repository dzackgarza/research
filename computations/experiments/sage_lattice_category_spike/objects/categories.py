r"""Sage category classes for the owned synthetic lattice spike.

Ratified organization (M-RATIFY): two SEPARATE categories, no shared root.

- ``Lattices(R)`` -- based free ``R``-modules with a symmetric ``K``-valued form,
  on ``Modules(R).WithBasis().FiniteDimensional()``. Possibly-degenerate base;
  ``Nondegenerate`` is an axiom attached by the constructor iff ``det(G) != 0``.
- ``DiscriminantForms(R)`` -- finite abelian groups (NOT "modules over ZZ")
  carrying a finite bilinear/quadratic form valued in a quotient module.

``K`` (the form value ring) is per-object via ``value_module()``; the categories
are parameterized by the module base ring ``R`` only. Shared form predicates live
in Python mixins keyed on abstract, fail-loud ``value_module()``/``gram_matrix``
hooks -- there is deliberately no mixin-level default for those hooks.
"""

from __future__ import annotations

from collections.abc import Sequence
from typing import TYPE_CHECKING, Any, cast

from sage.categories.category_types import Category_over_base_ring
from sage.categories.category_with_axiom import (
    CategoryWithAxiom_over_base_ring,
    all_axioms,
    axiom,
)
from sage.categories.commutative_additive_groups import CommutativeAdditiveGroups
from sage.categories.homsets import HomsetsCategory
from sage.categories.modules import Modules
from sage.categories.sets_cat import Sets
from sage.rings.integer_ring import ZZ
from sage.rings.rational_field import QQ

from ..algebra.domain_algebra import (
    BilinearDiscriminantForm as BilinearDiscriminantFormCarrier,
)
from ..algebra.domain_algebra import (
    CartanType,
    RawGramMatrix,
    RawMorphismMatrix,
)
from ..algebra.domain_algebra import (
    DefiniteLattice as DefiniteCarrier,
)
from ..algebra.domain_algebra import (
    DiscriminantForm as DiscriminantFormCarrier,
)
from ..algebra.domain_algebra import (
    HyperbolicLattice as HyperbolicCarrier,
)
from ..algebra.domain_algebra import (
    IndefiniteLattice as IndefiniteCarrier,
)
from ..algebra.domain_algebra import (
    IntegralNondegenerateLattice as IntegralNondegenerateCarrier,
)
from ..algebra.domain_algebra import (
    Lattice as LatticeCarrier,
)
from ..algebra.domain_algebra import (
    LatticeElement as LatticeElementCarrier,
)
from ..algebra.domain_algebra import (
    LatticeMorphism as LatticeMorphismCarrier,
)
from ..algebra.domain_algebra import (
    NondegenerateLattice as NondegenerateCarrier,
)
from ..algebra.domain_algebra import (
    PositiveDefiniteLattice as PositiveDefiniteCarrier,
)
from ..algebra.domain_algebra import (
    QuadraticDiscriminantForm as QuadraticDiscriminantFormCarrier,
)
from ..algebra.domain_algebra import (
    RootGeneratedLattice as RootGeneratedCarrier,
)
from ..algebra.domain_algebra import (
    SourcedDiscriminantForm as SourcedDiscriminantFormCarrier,
)

if TYPE_CHECKING:
    # Sage's abstract_method ships untyped; for type-checking use abc.abstractmethod
    # (typed, and permits the empty abstract bodies below). Runtime uses Sage's.
    from abc import abstractmethod as abstract_method
else:
    from sage.misc.abstract_method import abstract_method

_FORM_AXIOMS = (
    "Nondegenerate",
    "Integral",
    "Even",
    "Unimodular",
    "Definite",
    "PositiveDefinite",
    "NegativeDefinite",
    "Indefinite",
    "Hyperbolic",
    "RootGenerated",
    "Bilinear",
    "Quadratic",
    "WithSourceLattice",
)

for _axiom_name in _FORM_AXIOMS:
    if _axiom_name not in all_axioms:
        all_axioms.add(_axiom_name)


def _carrier_delta(carrier: type) -> type:
    r"""Sage's category framework injects only a ParentMethods class's OWN
    attributes and warns when the class has a superclass (inherited names are
    never copied). The domain-algebra classes subclass their base class for the
    static type hierarchy, so hand Sage a derived view holding exactly that
    class's own delta — projected mechanically, never written by hand."""
    delta = {
        name: value
        for name, value in vars(carrier).items()
        if not name.startswith("__")
    }
    delta["__doc__"] = carrier.__doc__
    return type("ParentMethods", (), delta)


class Lattices(Category_over_base_ring):
    r"""Based free ``R``-modules with a symmetric ``K``-valued form.

    Base is possibly-degenerate; ``Nondegenerate`` is an axiom subcategory.
    """

    def _repr_object_names(self) -> str:
        return f"synthetic lattices over {self.base_ring()}"

    def super_categories(self) -> list[Any]:
        # V0a-ratified leaner tree: no WithBasis — a based lattice owns its basis
        # vocabulary; the CombinatorialFreeModule element idiom must not reach
        # lattice elements. Every name the leaner tree stops inheriting is owned
        # on the concrete classes (basis/gens/gen/rank/random_element/...).
        return [Modules(self.base_ring()).FiniteDimensional()]

    def additional_structure(self) -> Lattices:
        return self

    class SubcategoryMethods:
        Nondegenerate = axiom("Nondegenerate")
        Integral = axiom("Integral")
        Even = axiom("Even")
        Unimodular = axiom("Unimodular")
        Definite = axiom("Definite")
        PositiveDefinite = axiom("PositiveDefinite")
        NegativeDefinite = axiom("NegativeDefinite")
        Indefinite = axiom("Indefinite")
        # signature (1, rank-1) refinement of indefinite nondegenerate lattices
        Hyperbolic = axiom("Hyperbolic")
        # even lattice generated by its roots {v : q(v) = +-2}; attached only by
        # construction provenance (section 1.3), never detected from the Gram
        RootGenerated = axiom("RootGenerated")

    ParentMethods = LatticeCarrier

    ElementMethods = LatticeElementCarrier

    def from_gram_matrix(
        self,
        gram_matrix: RawGramMatrix,
        label: str = "L",
        cartan_type: CartanType | None = None,
    ) -> LatticeCarrier:
        r"""Section 1.4: the functor from square symmetric matrices over the
        base ring into this category — the ONLY public entry into the language.

        Asserts its domain contract (ADDD: a violation is a caller-contract
        bug) and routes the object into its mathematical subcategory; provenance
        axioms (RootGenerated) ride the ``cartan_type`` flag, attached by the
        section-6 named constructors and never detected from the Gram.
        """
        from ..algebra.arithmetic import as_square_qq_matrix
        from .parents import synthetic_lattice

        base_ring = self.base_ring()
        assert base_ring in (ZZ, QQ), (
            f"lattice base ring must be ZZ or QQ; found={base_ring}; enter through Lattices(ZZ) or Lattices(QQ)"
        )
        gram = as_square_qq_matrix(gram_matrix)
        return cast(
            "LatticeCarrier",
            synthetic_lattice(gram, base_ring, label, cartan_type=cartan_type),
        )

    class MorphismMethods:
        pass

    class Homsets(HomsetsCategory):
        r"""Homsets of form-preserving lattice morphisms."""

        def extra_super_categories(self) -> list[Any]:
            return [Sets()]

        class ParentMethods:
            @abstract_method
            def from_matrix(
                self, matrix_data: RawMorphismMatrix
            ) -> LatticeMorphismCarrier:
                r"""Construct the lattice morphism represented by ``matrix_data``."""

        class ElementMethods:
            @abstract_method
            def kernel(self) -> LatticeCarrier:
                r"""Return the kernel lattice of this morphism."""

            @abstract_method
            def image(self) -> LatticeCarrier:
                r"""Return the image lattice of this morphism."""


class DiscriminantForms(Category_over_base_ring):
    r"""Finite abelian groups with a discriminant bilinear/quadratic form.

    Typed as a finite abelian group (fixing Sage's "modules over ZZ" mis-typing);
    the form is extra structure layered on the group.
    """

    def _repr_object_names(self) -> str:
        return f"synthetic discriminant forms over {self.base_ring()}"

    def from_form_data(
        self,
        gram_matrix: RawGramMatrix,
        quadratic_modulus: int = 2,
        invariants: Sequence[int] | None = None,
    ) -> DiscriminantFormCarrier:
        r"""Section 1.4: the finite-side functor — the ONLY constructor
        from form data (a quadratic generator Gram, its value modulus, and
        optionally an explicit group presentation) into this category. The
        lattice-side functor ``discriminant_group`` lands in its image, and
        the Sage-compatible ``TorsionQuadraticForm`` factory routes here."""
        from ..forms.discriminant_forms import SyntheticQuadraticDiscriminantForm

        return SyntheticQuadraticDiscriminantForm(
            gram_matrix, quadratic_modulus=quadratic_modulus, invariants=invariants
        )

    def super_categories(self) -> list[Any]:
        return [CommutativeAdditiveGroups().Finite()]

    def additional_structure(self) -> DiscriminantForms:
        return self

    class SubcategoryMethods:
        Bilinear = axiom("Bilinear")
        Quadratic = axiom("Quadratic")
        Nondegenerate = axiom("Nondegenerate")
        Even = axiom("Even")
        WithSourceLattice = axiom("WithSourceLattice")

    # The domain-algebra class IS this base category's ParentMethods (direct
    # assignment; the finite-quotient parent subsumes the former four abstract
    # stubs). Concrete parents inherit the class and shadow its declared
    # methods with real implementations.
    ParentMethods = DiscriminantFormCarrier

    class MorphismMethods:
        pass


class NondegenerateLattices(CategoryWithAxiom_over_base_ring):
    _base_category_class_and_axiom = (Lattices, "Nondegenerate")

    ParentMethods = _carrier_delta(NondegenerateCarrier)


class IntegralLattices(CategoryWithAxiom_over_base_ring):
    _base_category_class_and_axiom = (Lattices, "Integral")


class IntegralNondegenerateLattices(CategoryWithAxiom_over_base_ring):
    # Section 1.2: home of the discriminant/genus vocabulary (section 2.4). That
    # vocabulary is installed here in T1c; the class is declared now so the tree
    # and its routing exist.
    _base_category_class_and_axiom = (IntegralLattices, "Nondegenerate")

    ParentMethods = _carrier_delta(IntegralNondegenerateCarrier)


class EvenLattices(CategoryWithAxiom_over_base_ring):
    _base_category_class_and_axiom = (Lattices, "Even")

    def extra_super_categories(self) -> tuple[Any, ...]:
        return (Lattices(self.base_ring()).Integral(),)


class RootGeneratedLattices(CategoryWithAxiom_over_base_ring):
    # Section 1.2: even integral lattice generated by its roots {v : q(v) = +-2}.
    _base_category_class_and_axiom = (EvenLattices, "RootGenerated")

    ParentMethods = _carrier_delta(RootGeneratedCarrier)


class UnimodularLattices(CategoryWithAxiom_over_base_ring):
    _base_category_class_and_axiom = (Lattices, "Unimodular")

    def extra_super_categories(self) -> tuple[Any, ...]:
        return (Lattices(self.base_ring()).Integral(),)


class DefiniteLattices(CategoryWithAxiom_over_base_ring):
    _base_category_class_and_axiom = (Lattices, "Definite")

    ParentMethods = _carrier_delta(DefiniteCarrier)


class PositiveDefiniteLattices(CategoryWithAxiom_over_base_ring):
    _base_category_class_and_axiom = (Lattices, "PositiveDefinite")

    def extra_super_categories(self) -> tuple[Any, ...]:
        return (Lattices(self.base_ring()).Definite(),)

    ParentMethods = _carrier_delta(PositiveDefiniteCarrier)


class NegativeDefiniteLattices(CategoryWithAxiom_over_base_ring):
    _base_category_class_and_axiom = (Lattices, "NegativeDefinite")

    def extra_super_categories(self) -> tuple[Any, ...]:
        return (Lattices(self.base_ring()).Definite(),)


class IndefiniteLattices(CategoryWithAxiom_over_base_ring):
    _base_category_class_and_axiom = (Lattices, "Indefinite")

    ParentMethods = _carrier_delta(IndefiniteCarrier)


class HyperbolicLattices(CategoryWithAxiom_over_base_ring):
    # Section 1.2: signature_pair == (1, rank-1), rank >= 2 (Nikulin convention:
    # one positive square). Refines indefinite nondegenerate lattices.
    _base_category_class_and_axiom = (IndefiniteLattices, "Hyperbolic")

    ParentMethods = _carrier_delta(HyperbolicCarrier)

    def extra_super_categories(self) -> tuple[Any, ...]:
        return (Lattices(self.base_ring()).Indefinite().Nondegenerate(),)


class BilinearDiscriminantForms(CategoryWithAxiom_over_base_ring):
    _base_category_class_and_axiom = (DiscriminantForms, "Bilinear")

    ParentMethods = _carrier_delta(BilinearDiscriminantFormCarrier)


class QuadraticDiscriminantForms(CategoryWithAxiom_over_base_ring):
    _base_category_class_and_axiom = (DiscriminantForms, "Quadratic")

    ParentMethods = _carrier_delta(QuadraticDiscriminantFormCarrier)

    def extra_super_categories(self) -> tuple[Any, ...]:
        return (DiscriminantForms(self.base_ring()).Bilinear(),)


class NondegenerateDiscriminantForms(CategoryWithAxiom_over_base_ring):
    _base_category_class_and_axiom = (DiscriminantForms, "Nondegenerate")

    class ParentMethods:
        def pontryagin_dual(self) -> Any:
            r"""The canonical identification ``A ~ Hom(A, QQ/ZZ)`` as a typed
            object: index by an element to get its character. Placed on the
            Nondegenerate subcategory (spec section 4) — the identification along
            ``b`` exists exactly there, so definedness is placement, not a
            runtime guard."""
            from ..forms.discriminant_forms import PontryaginDualIdentification

            return PontryaginDualIdentification(self)


class EvenDiscriminantForms(CategoryWithAxiom_over_base_ring):
    _base_category_class_and_axiom = (DiscriminantForms, "Even")

    def extra_super_categories(self) -> tuple[Any, ...]:
        return (DiscriminantForms(self.base_ring()).Quadratic(),)


class WithSourceLatticeDiscriminantForms(CategoryWithAxiom_over_base_ring):
    _base_category_class_and_axiom = (DiscriminantForms, "WithSourceLattice")

    ParentMethods = _carrier_delta(SourcedDiscriminantFormCarrier)


Lattices.Nondegenerate = NondegenerateLattices
Lattices.Integral = IntegralLattices
Lattices.Even = EvenLattices
Lattices.Unimodular = UnimodularLattices
Lattices.Definite = DefiniteLattices
Lattices.PositiveDefinite = PositiveDefiniteLattices
Lattices.NegativeDefinite = NegativeDefiniteLattices
Lattices.Indefinite = IndefiniteLattices

IntegralLattices.Nondegenerate = IntegralNondegenerateLattices
EvenLattices.RootGenerated = RootGeneratedLattices
IndefiniteLattices.Hyperbolic = HyperbolicLattices

DiscriminantForms.Bilinear = BilinearDiscriminantForms
DiscriminantForms.Quadratic = QuadraticDiscriminantForms
DiscriminantForms.Nondegenerate = NondegenerateDiscriminantForms
DiscriminantForms.Even = EvenDiscriminantForms
DiscriminantForms.WithSourceLattice = WithSourceLatticeDiscriminantForms
