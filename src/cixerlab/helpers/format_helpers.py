import sympy as sp
import numpy as np
from typing import Iterable, MutableMapping, TypeAlias

from src.cixerlab.helpers.errors_helper import TypeNotExpected


SymbolLike: TypeAlias = str | sp.Symbol
MathematicalExpressionLike: TypeAlias = str | int | sp.Expr


def format_math_exprs(
    exprs: Iterable[MathematicalExpressionLike]
        ) -> tuple[sp.Expr]:
    """Format mathematical expressions as SymPy expressions.

    :param exprs: Expressions to format.
    :returns: A tuple that contains the formatted expressions.
    """
    formatted_exprs = []
    for expr in exprs:
        if isinstance(expr, sp.Expr):
            formatted_exprs.append(expr)
        else:
            formatted_expr = sp.parse_expr(str(expr))
            formatted_exprs.append(formatted_expr)
    return tuple(formatted_exprs)


def format_known_symbol_map(
    known_symbol_map: MutableMapping[
        SymbolLike,
        Iterable[MathematicalExpressionLike]]
        ) -> dict[sp.Symbol, np.ndarray]:
    """Format a mapping of symbols to their known values.

    :param known_symbol_map: A mapping where each key is a SymbolLike
        object and its value is an iterable of possible values.
        The values are MathematicalExpressionLike objects.
    :returns: The formatted mapping.
    """
    formatted_symbol_map = {}
    for symbol, values in known_symbol_map.items():
        formatted_symbol = format_to_symbol(symbol)
        formatted_values = format_to_value(values)
        formatted_symbol_map[formatted_symbol] = formatted_values
    return formatted_symbol_map


def format_to_symbol(symbol: SymbolLike) -> sp.Symbol:
    """Format a single symbol.

    :param symbol: A SymbolLike object.
    :raises TypeNotExpected: If the provided symbol cannot be converted to a
        SymPy Symbol.
    :raises TypeError: If the provided symbol is not an ASCII string.
    :return: A formatted SymPy Symbol object.
    """
    if isinstance(symbol, str):
        if symbol.isascii():
            formatted_symbol = sp.symbols(symbol)
            if isinstance(formatted_symbol, sp.Symbol):
                return formatted_symbol
            else:
                raise TypeNotExpected(
                    "Formatted symbol",
                    formatted_symbol,
                    sp.Symbol
                )
        else:
            raise TypeError(
                f"The symbols need to be ASCII. "
                f"The introduced symbol {symbol} is not ASCII."
            )
    else:
        return symbol


def format_to_value(
    values: Iterable[MathematicalExpressionLike]
        ) -> np.ndarray:
    """Format values as objects readable by SymPy.

    :param values: A homogeneous iterable of MathematicalExpressionLike
        objects.
    :return: A vector containing the values formatted as SymPy
        expressions.
    """
    formatted_values = []
    print(values)
    for val in values:
        if isinstance(val, sp.Expr):
            formatted_values.append(val)
        elif isinstance(val, str):
            formatted_values.append(sp.parse_expr(val))
        else:
            formatted_values.append(sp.parse_expr(str(val)))
    return np.array(formatted_values)
