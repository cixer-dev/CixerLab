import sympy as sp
from src.cixerlab.helpers import format_helpers as formatter
from typing import TypeAlias, Iterable, MutableMapping

from src.cixerlab.model.instancer_graph import InstancerGraph


SymbolLike: TypeAlias = str | sp.Symbol
MathematicalExpressionLike: TypeAlias = str | int | sp.Expr


class InstancerWrapper(InstancerGraph):
    """Wrap an InstancerGraph with support for string and numeric inputs."""
    def __init__(
        self,
        known_symbols_map:
            MutableMapping[
                SymbolLike,
                Iterable[MathematicalExpressionLike]
                ],
        math_exprs: Iterable[MathematicalExpressionLike]
    ) -> None:
        """Initialize the wrapper with known values and expressions.

        :param known_symbols_map: A mapping from symbols, given as strings or
            SymPy symbols, to iterables of possible values.
        :param math_exprs: An iterable of expressions given as strings,
            integers, or SymPy expressions.
        """
        formatted_known_symbols \
            = formatter.format_known_symbol_map(known_symbols_map)
        formatted_math_exprs \
            = formatter.format_math_exprs(math_exprs)
        super().__init__(
            formatted_known_symbols,
            formatted_math_exprs
        )
