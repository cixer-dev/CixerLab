from dataclasses import dataclass
from typing import Iterable, MutableMapping, TypeAlias

import numpy as np
import pytest
import sympy as sp

from src.cixerlab.wrappers.instancer_wrapper import InstancerWrapper


SymbolLike: TypeAlias = str | sp.Symbol
MathematicalExpressionLike: TypeAlias = str | int | sp.Expr


@dataclass
class InstanceWrapperData:
    raw_known_symbols_map: MutableMapping[
        SymbolLike,
        Iterable[MathematicalExpressionLike],
    ]
    raw_math_exprs: Iterable[MathematicalExpressionLike]
    expected_known_symbols_map: dict[sp.Symbol, np.ndarray]
    expected_math_exprs: tuple[sp.Expr, ...]


m, b, x = sp.symbols("m b x")
a, c = sp.symbols("a c")
rate = sp.Symbol("rate")
theta = sp.Symbol("theta")


@pytest.fixture(
    params=[
        InstanceWrapperData(
            raw_known_symbols_map={"m": (10,), b: (2,)},
            raw_math_exprs=("m*x + b", "x - 3"),
            expected_known_symbols_map={
                m: np.array([10]),
                b: np.array([2]),
            },
            expected_math_exprs=(m * x + b, x - 3),
        ),
        InstanceWrapperData(
            raw_known_symbols_map={a: ("3",), "c": (4,)},
            raw_math_exprs=("a**2 + c", "sqrt(x)"),
            expected_known_symbols_map={
                a: np.array([3]),
                c: np.array([4]),
            },
            expected_math_exprs=(a**2 + c, sp.sqrt(x)),
        ),
        InstanceWrapperData(
            raw_known_symbols_map={"rate": ("5", "6")},
            raw_math_exprs=("sin(x)", "cos(x)", "exp(x)"),
            expected_known_symbols_map={
                rate: np.array([5, 6]),
            },
            expected_math_exprs=(
                sp.sin(x),
                sp.cos(x),
                sp.exp(x),
            ),  # type: ignore
        ),
        InstanceWrapperData(
            raw_known_symbols_map={theta: (-2,), "b": (7,)},
            raw_math_exprs=("theta*x - b", "x**3"),
            expected_known_symbols_map={
                theta: np.array([-2]),
                b: np.array([7]),
            },
            expected_math_exprs=(theta * x - b, x**3),
        ),
        InstanceWrapperData(
            raw_known_symbols_map={},
            raw_math_exprs=("x**2 + 1", "log(x)"),
            expected_known_symbols_map={},
            expected_math_exprs=(x**2 + 1, sp.log(x)),  # type: ignore
        ),
    ],
    ids=[
        "linear-expressions",
        "square-root-expression",
        "trigonometric-and-exponential-expressions",
        "negative-known-value",
        "empty-known-symbol-map",
    ],
)
def instance_wrapper_data(
    request: pytest.FixtureRequest,
) -> InstanceWrapperData:
    return request.param


class TestInstanceWrapper:
    @pytest.fixture(autouse=True)
    def setup(self, instance_wrapper_data: InstanceWrapperData) -> None:
        self.data = instance_wrapper_data
        self.instance = InstancerWrapper(
            self.data.raw_known_symbols_map,
            self.data.raw_math_exprs,
        )

    def test_known_symbols_are_formatted(self) -> None:
        actual = self.instance.known_symbols_map
        expected = self.data.expected_known_symbols_map

        assert actual.keys() == expected.keys()
        for symbol, expected_values in expected.items():
            np.testing.assert_equal(actual[symbol], expected_values)

    def test_expressions_are_formatted(self) -> None:
        assert (
            tuple(self.instance.expressions)
            == self.data.expected_math_exprs
        )
