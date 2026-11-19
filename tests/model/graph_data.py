from dataclasses import dataclass
from typing import Optional

import numpy as np
import sympy as sp


@dataclass
class GraphData:
    """Store expression and expected graph test data."""

    expr: sp.Expr
    known_symbols_map: dict[sp.Symbol, np.ndarray]
    is_dag: bool
    unknown_symbols: set[sp.Symbol]
    formatted_symbol_to_dependency: dict[str, list[str]]
    symbol_to_values: Optional[dict[sp.Symbol, np.ndarray]]
    update_test_known_symbols: dict[sp.Symbol, np.ndarray]
    test_solution_to_subs: tuple[sp.Expr, np.flatiter]
