__all__ = [
    "assert_mapping_equal",
    "assert_scalar_equal",
]

from collections.abc import Mapping, Sequence
from math import isnan
from typing import TypeVar

K = TypeVar("K")


def assert_scalar_equal(s1: object, s2: object, /) -> None:
    __tracebackhide__ = True
    assert type(s1) is type(s2)
    if isinstance(s1, float) and isinstance(s2, float) and isnan(s2):
        assert isnan(s1)
        assert type(s1) is float
    else:
        assert s1 == s2


def assert_mapping_equal(m1: Mapping[K, object], m2: Mapping[K, object], /) -> None:
    __tracebackhide__ = True
    # note that key insertion order matters in this comparison
    assert list(m2.keys()) == list(m1.keys())
    for v1, v2 in zip(m1.values(), m2.values(), strict=True):
        match v1, v2:
            case Mapping() as mv1, Mapping() as mv2:
                assert_mapping_equal(mv1, mv2)
            case Sequence() as sv1, Sequence() as sv2:
                for s1, s2 in zip(sv1, sv2, strict=True):
                    assert_scalar_equal(s1, s2)
            case _:
                assert_scalar_equal(v1, v2)
