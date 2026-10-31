import numpy as np
import sympy as sp


class ExpressionAnalyzerData:
    def __init__(
        self,
        expression: sp.Expr,
        known_symbols_map: dict[sp.Symbol, np.ndarray],
        known_symbols: set[sp.Symbol],
        unknown_symbols: set[sp.Symbol],
        symbols_in_expr: set[sp.Symbol],
        formatted_symbol_to_dependency: dict[str, list[str]],
    ) -> None:
        self.expression = expression
        self.known_symbols_map = known_symbols_map
        self.known_symbols = known_symbols
        self.unknown_symbols = unknown_symbols
        self.symbols_in_expr = symbols_in_expr
        self.formatted_symbol_to_dependency \
            = formatted_symbol_to_dependency
