from typing import Optional

import numpy as np
import sympy as sp


class GraphData:
    """Store expression and expected graph test data."""

    def __init__(
        self,
        expr: sp.Expr,
        known_symbols_map: dict[sp.Symbol, np.ndarray],
        is_dag: bool,
        unknown_symbols: set[sp.Symbol],
        formatted_symbol_to_dependency: dict[str, list[str]],
        symbol_to_values: Optional[dict[sp.Symbol, np.ndarray]],
        update_test_known_symbols: dict[sp.Symbol, np.ndarray],
        test_solution_to_subs: tuple[sp.Expr, np.flatiter],
    ):
        self.expr = expr
        self.known_symbols = known_symbols_map
        self.is_dag = is_dag
        self.unknown_symbols = unknown_symbols
        self.formatted_symbol_to_dependency = (
            formatted_symbol_to_dependency
        )
        self.symbol_to_values = symbol_to_values
        self.update_test_known_symbols = update_test_known_symbols
        self.test_solution_to_subs = test_solution_to_subs
