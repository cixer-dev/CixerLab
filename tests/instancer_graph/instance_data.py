from typing import Iterable, Optional

import sympy as sp
import numpy as np

from src.model.instancer_graph.graph_wrapper.main import GraphWrapper


class InstanceData:
    """
    Store the data needed a TestGraphInstance in the return
    of fixtures in its module.
    """
    def __init__(
        self,
        known_symbols_map: dict[sp.Symbol, np.ndarray],
        exprs: Iterable[sp.Expr],
        exprs_to_dependency: dict[sp.Expr, set[sp.Symbol]],
        solvable_exprs: Iterable[sp.Expr],
        graphs: set[GraphWrapper],
        dags: set[GraphWrapper],
        exprs_adjacent_to_dags: set[GraphWrapper],
        solvable_symbols: set[sp.Symbol],
        solvable_symbols_to_value: dict[sp.Symbol, np.ndarray],
        test_expr: Optional[sp.Expr],
        test_dag: Optional[GraphWrapper],
        test_solved_symbols: dict[sp.Symbol, np.ndarray],
        test_solved_exprs: set[sp.Expr]
    ) -> None:
        self.known_symbols = known_symbols_map
        self.exprs = exprs
        self.exprs_to_dependency = exprs_to_dependency
        self.solvable_exprs = solvable_exprs
        self.graphs = graphs
        self.dags = dags
        self.exprs_adjacent_to_dags = exprs_adjacent_to_dags
        self.solvable_symbols = solvable_symbols
        self.solvable_symbols_to_value = solvable_symbols_to_value
        self.test_expr = test_expr
        self.test_dag = test_dag
        self.test_solved_symbols = test_solved_symbols
        self.test_solved_exprs = test_solved_exprs
