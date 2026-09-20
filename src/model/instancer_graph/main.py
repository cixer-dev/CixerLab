from typing import Mapping

import igraph as ig
import numpy as np
from numpy.typing import NDArray
import sympy as sp

from src.model.instancer_graph.equation_graphs.main import EquationGraph
import src.model.helpers.debug_helpers as debug


class InstancerGraph(ig.Graph):
    def __init__(
        self,
        known_vars: Mapping[str, sp.Number],
        equations: tuple[sp.Expr, ...]
    ):
        self.known_vars = known_vars
        self.equations = equations
        self.eq_graphs = self.create_eq_graphs()
        self.adjacency_matrix: NDArray[np.int64] = self.calc_adjacency_matrix()
        super().__init__()

        print("instance was initialized")
        debug.print_attributes(
            ("eq_graphs", "adjacency_matrix"),
            (self.eq_graphs, self.adjacency_matrix)
        )

    def create_eq_graphs(self) -> list[EquationGraph]:
        eq_graphs = []
        for eq in self.equations:
            eq_graph = EquationGraph(eq, self.known_vars)
            eq_graphs.append(eq_graph)
        return eq_graphs

    def calc_adjacency_matrix(self) -> NDArray[np.int64]:
        eq_graphs_count = len(self.eq_graphs)

        adjacency_matrix = np.zeros(
            (eq_graphs_count, eq_graphs_count),
            dtype=np.int64,
        )

        for index_i, eq_graph_i in enumerate(self.eq_graphs):
            unknown_vars_i: set = eq_graph_i.unknown_vars
            for index_j, eq_graph_j in enumerate(self.eq_graphs):
                unknown_vars_j: set = eq_graph_j.unknown_vars
                if index_i == index_j:
                    continue
                common_unknown_vars = unknown_vars_i.intersection(
                    unknown_vars_j
                )
                common_vars_cardinality = len(common_unknown_vars)
                adjacency_matrix[index_i, index_j] = common_vars_cardinality
        return adjacency_matrix
