from typing import Mapping

import igraph as ig
import sympy as sp

from src.model.instancer_graph.equation_graphs.equation_analyzer \
    import EquationAnalyzer
from src.model.helpers import debug_helpers as debug


class EquationGraphWrapper:
    def __init__(
        self,
        eq: sp.Expr,
        known_vars_map: Mapping[str, sp.Number],
    ) -> None:
        eq_analyzer = EquationAnalyzer(eq, known_vars_map)

        self.unknown_vars = eq_analyzer.unknown_vars
        self.dependency_map = eq_analyzer.dependency_map
        self.source_graph \
            = ig.Graph.ListDict(self.dependency_map, directed=True)
        self.is_dag = self.source_graph.is_dag()

        debug.print_attribute("DAG condition", self.is_dag)
