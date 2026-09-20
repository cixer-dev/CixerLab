from typing import Mapping

import igraph as ig
import sympy as sp

from src.model.instancer_graph.equation_graphs.equation_analyzer \
    import EquationAnalyzer


class EquationGraph(ig.Graph):
    def __init__(
        self,
        eq: sp.Expr,
        known_vars_map: Mapping[str, sp.Number]
            ):
        super().__init__(directed=True)
        eq_analyzer = EquationAnalyzer(eq, known_vars_map)
        self.unknown_vars = eq_analyzer.unknown_vars
