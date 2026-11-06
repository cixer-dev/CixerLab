import sympy as sp
import numpy as np
import pytest
from typing import Iterable, TypeAlias, MutableMapping

from src.cixerlab.model.helpers import format_helpers as formatter


SymbolLike: TypeAlias = str | sp.Symbol
MathematicalExpressionLike: TypeAlias = str | int | sp.Expr

a, b, c, d, e, x, x_0 = sp.symbols("a b c d e x x_0")


@pytest.mark.parametrize(
    "exprs, expected",
    [
        (
            (
                "a**2 + b**2 - c**2",
                "c + d - e/2"
            ),
            (
                a**2 + b**2 - c**2,
                c + d - e * sp.Rational(1, 2)
            ),
        ),
        (
            (
                "d*x_0 - 50",
                "d - x_0 - 350"
            ),
            (
                d * x_0 - 50,
                d - x_0 - 350
            ),
        ),
        (
            (
                "1/2 * x**2",
                "3*x**(1/2)"
            ),
            (
                sp.Rational(1, 2) * x**2,
                3 * x**sp.Rational(1, 2)
            ),
        ),
        (
            (
                "sin(x/2) - 2**x",
                "2 - x"
            ),
            (
                sp.sin(x * sp.Rational(1, 2)) - 2**x, 2 - x
            ),
        ),
        (
            (
                "log(x) + cos(x)",
                "sqrt(a**2 + b**2)"
            ),
            (
                sp.log(x) + sp.cos(x),  # type: ignore
                sp.sqrt(a**2 + b**2)
            ),
        ),
    ],
)
def test_format_math_exprs(
    exprs: Iterable[MathematicalExpressionLike],
    expected: tuple[sp.Expr, ...],
) -> None:
    formatted_math_exprs = formatter.format_math_exprs(exprs)
    assert expected == formatted_math_exprs


@pytest.mark.parametrize(
    "known_symbols_map, expected",
    [
        (
            {"a": ("x + 1", "x**2"), b: ("sin(x)",)},
            {
                a: np.array([x + 1, x**2], dtype=object),
                b: np.array([sp.sin(x)], dtype=object),
            },
        ),
        (
            {c: ("a*b",), "d": ("sqrt(x)", "log(x)")},
            {
                c: np.array([a * b], dtype=object),
                d: np.array([sp.sqrt(x), sp.log(x)], dtype=object),
            },
        ),
        (
            {"x_0": ("-1 + 0", "3 + 5/2"), e: ("2**x", "cos(x)")},
            {
                x_0: np.array([-1, sp.Rational(11, 2)], dtype=object),
                e: np.array([2**x, sp.cos(x)], dtype=object),
            },
        ),
        (
            {a: ("x/3", "exp(x)")},
            {
                a: np.array(
                    [x * sp.Rational(1, 3), sp.exp(x)],
                    dtype=object,
                ),
            },
        ),
        (
            {"b": ("x**3 - 4*x",), c: ("tan(x)", abs(x))},
            {
                b: np.array([x**3 - 4 * x], dtype=object),
                c: np.array([sp.tan(x), sp.Abs(x)], dtype=object),
            },
        ),
    ],
)
def test_format_known_symbols(
    known_symbols_map: MutableMapping[
        SymbolLike,
        Iterable[MathematicalExpressionLike],
    ],
    expected: dict[sp.Symbol, np.ndarray],
) -> None:
    formatted_symbols_map = formatter.format_known_symbol_map(
        known_symbols_map
    )

    assert formatted_symbols_map.keys() == expected.keys()
    for symbol, expected_values in expected.items():
        np.testing.assert_equal(
            formatted_symbols_map[symbol],
            expected_values,
        )


@pytest.mark.parametrize(
    "symbol, expected",
    [
        ("a", a),
        ("x_0", x_0),
        (b, b),
        ("theta", sp.Symbol("theta")),
        (sp.Symbol("rate"), sp.Symbol("rate")),
    ],
)
def test_format_to_symbol(symbol: SymbolLike, expected: sp.Symbol) -> None:
    formatted_symbol = formatter.format_to_symbol(symbol)
    assert expected == formatted_symbol


@pytest.mark.parametrize(
    "values, expected",
    [
        (
            ("2", "4", "6", "8"),
            np.array([2, 4, 6, 8]),
        ),
        (
            ("1/2", "-3/4", "7/5"),
            np.array(
                [
                    sp.Rational(1, 2),
                    sp.Rational(-3, 4),
                    sp.Rational(7, 5),
                ],
                dtype=object,
            ),
        ),
        (
            (sp.Integer(3) + sp.I, sp.Integer(-2) - 4 * sp.I),
            np.array(
                [3 + sp.I, -2 - 4 * sp.I],
                dtype=object,
            ),
        ),
        (
            (
                "diff(x**2 + 25)",
                "diff(sin(x))",
                "diff(exp(x))"
            ),
            np.array(
                [
                    2 * x,
                    sp.cos(x),
                    sp.exp(x),
                ],
                dtype=object
            )
        ),
        (
            ("-5/2", "11/3"),
            np.array(
                [sp.Rational(-5, 2), sp.Rational(11, 3)],
                dtype=object,
            ),
        ),
    ],
)
def test_format_to_value(
    values: Iterable[MathematicalExpressionLike],
    expected: tuple[np.ndarray, ...],
) -> None:
    formatted_values = formatter.format_to_value(values)
    print(type(formatted_values), "ff", type(expected))
    for actual, expected_value in zip(formatted_values, expected):
        np.testing.assert_equal(actual, expected_value)
