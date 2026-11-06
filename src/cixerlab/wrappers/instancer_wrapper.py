import sympy as sp
from src.cixerlab.model.helpers import format_helpers as formatter
from typing import TypeAlias, Iterable, MutableMapping

from src.cixerlab.model.instancer_graph.main import InstancerGraph


SymbolLike: TypeAlias = str | sp.Symbol
MathematicalExpressionLike: TypeAlias = str | int | sp.Expr


class InstancerWrapper(InstancerGraph):
    def __init__(
        self,
        known_symbols_map:
            MutableMapping[
                SymbolLike,
                Iterable[MathematicalExpressionLike]
                ],
        math_exprs: Iterable[MathematicalExpressionLike]
    ) -> None:
        formatted_known_symbols \
            = formatter.format_known_symbol_map(known_symbols_map)
        formatted_math_exprs \
            = formatter.format_math_exprs(math_exprs)
        super().__init__(
            formatted_known_symbols,
            formatted_math_exprs
        )
