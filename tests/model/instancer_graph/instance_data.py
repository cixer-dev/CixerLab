from dataclasses import dataclass
from typing import Iterable, Optional

import numpy as np
import sympy as sp

from src.cixerlab.model.instancer_graph.graph_wrapper.main import GraphWrapper


@dataclass
class InstanceData:
    """Store data used by the TestInstancerGraph fixtures."""

    known_symbols_map: dict[sp.Symbol, np.ndarray]
    exprs: Iterable[sp.Expr]
    exprs_to_dependency: dict[sp.Expr, set[sp.Symbol]]
    solvable_exprs: Iterable[sp.Expr]
    graphs: set[GraphWrapper]
    dags: set[GraphWrapper]
    exprs_adjacent_to_dags: set[GraphWrapper]
    solvable_symbols: set[sp.Symbol]
    solvable_symbols_to_value: dict[sp.Symbol, np.ndarray]
    test_expr: Optional[sp.Expr]
    test_dag: Optional[GraphWrapper]
    test_solved_symbols: dict[sp.Symbol, np.ndarray]
    test_solved_exprs: set[sp.Expr]
