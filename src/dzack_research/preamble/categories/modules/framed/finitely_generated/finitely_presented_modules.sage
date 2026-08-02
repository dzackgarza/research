r"""Finitely presented modules over a base ring.

Defines ``FinitelyPresentedModules`` as the category of finitely presented modules over a base ring $R$,
declaring ``FinitelyGeneratedModules(R)`` in its supercategories.
"""

from typing import Any

from sage.categories.category_types import Category_over_base_ring
from sage.categories.homset import Hom
from sage.categories.morphism import SetMorphism
from sage.matrix.constructor import matrix
from sage.matrix.matrix0 import Matrix
from sage.misc.misc_c import prod
from sage.modules.free_module_element import FreeModuleElement, vector
from sage.rings.integer_ring import ZZ
from sage.structure.element import Element
from sage.structure.parent import Parent
from sage.structure.richcmp import richcmp

from sage_lattice_category_spike.objects.sets import Sets
from sage_lattice_category_spike.objects.underlying_sets import UnderlyingSet


class FinitelyPresentedModules(Category_over_base_ring):
    r"""Category of finitely presented modules over a base ring $R$."""

    @classmethod
    def _repr_object_names(cls) -> str:
        return "finitely presented modules"

    def super_categories(self) -> list:
        return [FinitelyGeneratedModules(self.base_ring())]

    class ParentMethods:
        def is_finitely_presented(self: Any) -> bool:
            r"""Return whether this module is finitely presented."""
            return True


class FinitelyPresentedModuleElement(Element):
    r"""An element of a presented module, reduced modulo its relations."""

    def __init__(self, parent: Any, coordinates: Any) -> None:
        Element.__init__(self, parent)
        self._coordinates_ = parent._reduce(coordinates)

    def _coordinates(self) -> Any:
        return self._coordinates_

    def _lift(self) -> Any:
        return self._coordinates_

    def _add_(self, other: Any) -> "FinitelyPresentedModuleElement":
        return self.parent()._from_coordinates(self._coordinates_ + other._coordinates_)

    def _sub_(self, other: Any) -> "FinitelyPresentedModuleElement":
        return self.parent()._from_coordinates(self._coordinates_ - other._coordinates_)

    def _neg_(self) -> "FinitelyPresentedModuleElement":
        return self.parent()._from_coordinates(-self._coordinates_)

    def _lmul_(self, factor: Any) -> "FinitelyPresentedModuleElement":
        return self.parent()._from_coordinates(
            self.parent().base_ring()(factor) * self._coordinates_
        )

    _rmul_ = _lmul_

    def _richcmp_(self, other: Any, op: int) -> bool:
        return richcmp(self._coordinates_, other._coordinates_, op)

    def __hash__(self) -> int:
        return hash(tuple(self._coordinates_))


class FinitelyPresentedModule(Parent):
    r"""The cokernel of a morphism of finite free modules.

    The relation morphism may have arbitrary rank, so this includes free,
    torsion, and mixed finitely presented modules.  The rows of its matrix are
    relations on the named generators of the codomain.
    """

    Element = FinitelyPresentedModuleElement

    def __init__(self, presentation: Any) -> None:
        assert isinstance(presentation, (ModuleMorphism, FormMorphism)), (
            "a presentation is a morphism of framed modules"
        )
        codomain = presentation.codomain()
        base_ring = codomain.base_ring()
        relations = matrix(base_ring, presentation.matrix())
        assert relations.ncols() == codomain.num_module_generators(), (
            "the presentation matrix does not have the codomain's number of "
            "module generators as its number of columns"
        )
        Parent.__init__(
            self,
            base=base_ring,
            category=FinitelyPresentedModules(base_ring),
        )
        self._presentation = presentation
        self._relations = relations
        match base_ring:
            case ring if ring is ZZ:
                self._normal_form = relations.hermite_form(
                    include_zero_rows=False
                )
            case ring if ring.is_field():
                self._normal_form = relations.echelon_form()
            case _:
                raise NotImplementedError(
                    "finitely presented modules currently require ZZ or a field"
                )
        refine(self, FinitelyPresentedModules(base_ring))
        if base_ring is ZZ and self.is_torsion():
            refine(self, FinitelyPresentedTorsionModules(base_ring))
        source = _underlying_module(codomain)
        source_generator_morphism = source.underlying_set_map()
        quotient_generator_morphism = SetMorphism(
            Hom(
                source_generator_morphism.domain(),
                UnderlyingSet(self),
                Sets(),
            ),
            lambda element_of_S: self._from_coordinates(
                _coordinate_vector(
                    source_generator_morphism(element_of_S)
                )
            ),
        )
        self._framing_morphism = framing_morphism(
            source,
            self,
            quotient_generator_morphism,
        )

    def framing_morphism(self) -> "FramingMorphism":
        return self._framing_morphism

    def presentation(self) -> Any:
        return self._presentation

    def relations(self) -> Any:
        r"""Return the finite set of defining relations as elements of the free framing module."""
        return finite_ordered_set(self._presentation.images())

    def relation_matrix(self) -> Matrix:
        return self._relations

    def smith_form(self) -> Any:
        r"""Return the canonical isomorphism to the invariant-factor presentation as a slice object."""
        return self.presentation().smith_form()

    def module_generators(self) -> tuple:
        r"""Return the module generators $e_i \in U(M)$."""
        return tuple(self.generating_set())

    def module_generating_set(self) -> Any:
        r"""Return the set of module generators $S = U(M)$."""
        return self.generating_set()

    def num_module_generators(self) -> Any:
        r"""Return the number of module generators $|U(M)|$."""
        return self.module_generating_set().cardinality()

    def ngens(self) -> Any:
        return self.num_module_generators()

    def rank(self) -> Any:
        return ZZ(self.num_module_generators() - self._presentation.matrix().rank())

    def is_torsion(self) -> bool:
        return self.base_ring() is ZZ and self.rank() == 0

    def is_torsion_free(self) -> bool:
        if self.base_ring() is not ZZ:
            raise NotImplementedError("torsion-free decision for presented modules over general rings R != ZZ is not implemented")
        return len(self.invariants()) == 0

    def is_zero(self) -> bool:
        return all(e_i == self.zero() for e_i in self.module_generators())

    def invariants(self) -> tuple:
        assert self.base_ring() is ZZ, "invariants are defined here over ZZ"
        smith_iso = self.presentation().smith_form()
        target = smith_iso.codomain()
        return tuple(
            abs(entry) for entry in target._relations.diagonal() if abs(entry) > 1
        )

    def cardinality(self) -> Any:
        assert self.is_torsion(), "a module with positive rank is infinite"
        return prod(self.invariants(), ZZ.one())

    def exponent(self) -> Any:
        invariants = self.invariants()
        return invariants[-1] if invariants else ZZ.one()

    def zero(self) -> FinitelyPresentedModuleElement:
        return self._from_coordinates(
            [self.base_ring().zero()] * self.ngens()
        )

    def linear_combination(self, coefficients: Any) -> FinitelyPresentedModuleElement:
        match coefficients:
            case dict():
                coefficient_function = coefficients
            case list() | tuple() | FreeModuleElement():
                coefficient_function = _finite_coefficient_function(
                    self, coefficients
                )
            case _:
                raise TypeError(
                    "coefficients are a finite function or a coordinate "
                    "vector in the ordered generating set"
                )
        return FramedModules.ParentMethods.linear_combination(
            self,
            coefficient_function,
        )

    def _reduce(self, coordinates: Any) -> Any:
        result = vector(self.base_ring(), list(coordinates))
        assert len(result) == self.ngens(), (
            f"this module has {self.ngens()} coordinates, got {len(result)}"
        )
        for row in self._normal_form.rows():
            pivot = next((i for i, entry in enumerate(row) if entry != 0), None)
            if pivot is None:
                continue
            match self.base_ring():
                case ring if ring is ZZ:
                    coefficient = result[pivot] // row[pivot]
                case ring if ring.is_field():
                    coefficient = result[pivot] / row[pivot]
                case _:
                    raise NotImplementedError(
                        "normal-form reduction currently requires ZZ or a field"
                    )
            result -= coefficient * row
        return result

    def reduce(self, coordinates: Any) -> Any:
        r"""Return the canonical representative modulo the presentation."""
        return self._reduce(coordinates)

    def _from_coordinates(self, coordinates: Any) -> FinitelyPresentedModuleElement:
        return self.element_class(self, coordinates)

    def _element_constructor_(self, x: Any) -> FinitelyPresentedModuleElement:
        assert isinstance(x, FinitelyPresentedModuleElement) and x.parent() is self, (
            f"{x} is not an element of {self}; construct classes using this "
            "module's generators or linear_combination"
        )
        return x

    def __contains__(self, x: Any) -> bool:
        return isinstance(x, FinitelyPresentedModuleElement) and x.parent() is self

    def _repr_(self) -> str:
        return (
            f"Finitely presented module on {self.ngens()} generators over "
            f"{self.base_ring()}"
        )
