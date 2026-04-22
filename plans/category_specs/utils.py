from collections.abc import Callable, Iterable
from typing import TypeVar

T = TypeVar("T")


def partition_list(L: list[T], f: Callable[T, bool]) -> tuple[list[T], list[T]]:
    return [x for x in L if f(x)], [x for x in L if not f(x)]


def partition_set(L: set[T], f: Callable[T, bool]) -> tuple[set[T], set[T]]:
    return {x for x in L if f(x)}, {x for x in L if not f(x)}


def partition_gen(L: Iterable[T], f: Callable[T, bool]) -> tuple[Iterable[T], Iterable[T]]:
    return filter(f, L), filter(lambda x: not f(x), L)


def refine_category(obj, category):
    """
    Refine an object's category, with ABC abstract-method validation.

    This patches Sage's ``_refine_category_`` to check for unimplemented
    ABC abstract methods after class reassignment. Sage's mechanism bypasses
    ABC's instantiation checks by reassigning ``__class__`` after the
    object already exists, so we validate manually.

    The key insight is that ``_refine_category_`` bypasses ABC's instantiation
    checks by reassigning ``self.__class__`` after the object already exists. You need
    to manually check ``__abstractmethods__`` after the reassignment.

    Citations
    --------
    - File: src/sage/structure/parent.pyx (L429-438)
    - File: src/sage/structure/sage_object.pyx (L605-650)

    Raises
    ------
    TypeError
        If an abstract method from any class in the MRO is not implemented.
    """
    # Call Sage's _refine_category_ (this does the class reassignment)
    obj._refine_category_(category)

    # Check for unimplemented ABC abstract methods after reassignment

    for cls in obj.__class__.mro():
        if hasattr(cls, "__abstractmethods__"):
            unimplemented = cls.__abstractmethods__
            if unimplemented:
                for method in unimplemented:
                    if not hasattr(obj, method):
                        raise TypeError(
                            f"Can't refine category: abstract method {method!r} from {cls.__name__!r} not implemented"
                        )
                    method_func = getattr(obj, method)
                    # Check if the method is still an abstractmethod (not implemented)
                    # Per user's approach: check class name directly
                    if getattr(method_func, "__class__", None).__name__ == "abstractmethod":
                        raise TypeError(
                            f"Can't refine category: abstract method {method!r} from {cls.__name__!r} not implemented"
                        )


# ============================================================================
# ABC Test for category refinement
# ============================================================================


def _setup_abc_test():
    """
    Test that ABC abstract-method validation works in category refinement.

    This demonstrates the ABC check issue: when using ``@abstractmethod`` from
    Python's ``abc`` module with a Sage category, it should properly raise
    TypeError during instantiation if the method is not implemented.

    Example::

        >>> from abc import ABC, abstractmethod
        >>> from sage.categories.rings import Rings
        >>> from sage.structure.parent import Parent
        >>>
        >>> class MyRings(Rings):
        ...     class ParentMethods(ABC):
        ...         @abstractmethod
        ...         def my_method(self):
        ...             pass
        >>>
        >>> # This WILL raise an error during instantiation
        >>> class MyParent(Parent):
        ...     def __init__(self):
        ...         Parent.__init__(self, category=MyRings())
        >>>
        >>> MyParent()  # TypeError: Can't instantiate abstract class...
    """
    from abc import ABC as AbcModule
    from abc import abstractmethod

    from sage.categories.rings import Rings
    from sage.structure.parent import Parent

    class MyRings(Rings):
        class ParentMethods(AbcModule):
            @abstractmethod
            def my_method(self):
                pass

    # This should raise an error during instantiation
    class MyParent(Parent):
        def __init__(self):
            Parent.__init__(self, category=MyRings())

    return MyParent
