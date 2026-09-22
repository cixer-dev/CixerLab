from typing import Mapping

import igraph as ig
import sympy as sp

from src.model.instancer_graph.equation_graphs.main import EquationGraphWrapper
import src.model.helpers.debug_helpers as debug


class InstancerGraph(ig.Graph):
    def __init__(
        self,
        known_vars: Mapping[str, sp.Number],
        equations: tuple[sp.Expr, ...]
    ):
        self.known_vars = known_vars
        self.equations = equations
        self.eq_graphs = self._create_eq_graphs()
        self.graph_dependency_map = self._get_graph_dependency_map()
        self.dag_graphs = self._get_dag_graphs()

        debug.print_attributes(
            (
                "eq_graphs",
                "graph_dependency_map",
                "dag_graphs"
            ),
            (
                self.eq_graphs,
                self.graph_dependency_map,
                self.dag_graphs
            )
        )

    def _create_eq_graphs(self) -> list[EquationGraphWrapper]:
        eq_graphs = []
        for eq in self.equations:
            eq_graph = EquationGraphWrapper(eq, self.known_vars)
            eq_graphs.append(eq_graph)
        return eq_graphs

    def _get_graph_dependency_map(self) -> \
            dict[EquationGraphWrapper, list[EquationGraphWrapper]]:
        graph_dependency_map = {}
        for eq_graph_i in self.eq_graphs:
            unknown_vars_i: set = eq_graph_i.unknown_vars
            for eq_graph_j in self.eq_graphs:
                unknown_vars_j: set = eq_graph_j.unknown_vars
                if eq_graph_i == eq_graph_j:
                    continue
                common_unknown_vars = unknown_vars_i.intersection(
                    unknown_vars_j
                )
                if common_unknown_vars:
                    try:
                        graph_dependency_map[eq_graph_j].append(eq_graph_i)
                    except KeyError:
                        graph_dependency_map[eq_graph_j] = [eq_graph_i]
        return graph_dependency_map

    def _get_dag_graphs(self) -> list[EquationGraphWrapper]:
        dag_graphs = [graph for graph in self.eq_graphs if graph.is_dag]
        return dag_graphs
