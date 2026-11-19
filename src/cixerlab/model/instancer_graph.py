from typing import Iterable

import sympy as sp
import numpy as np

from src.cixerlab.model.graph_wrapper import GraphWrapper


class InstancerGraph:
    """
    Main graph that processes the global graph topological sorting, solving
    and business logic.
    """
    def __init__(
        self,
        known_symbols_map: dict[sp.Symbol, np.ndarray],
        expressions: Iterable[sp.Expr]
    ):
        """Initialize the graph with known symbol values and expressions.

        :param expressions: An iterable of SymPy expressions.
        :param known_symbols_map: A mapping whose keys are SymPy symbols and
            whose values are vectors of possible values. These
            values must be compatible with SymPy's solve function and may be
            Python primitives, NumPy values, or SymPy values.
        """
        self.known_symbols_map = known_symbols_map
        self.expressions = expressions
        self.solved_exprs = set()

    def solve_solvable_symbols(self) -> None:
        """Find and solve unknown symbols in expressions whose graphs are DAGs.

        Update the known-symbols mapping with each DAG's solutions. Then
        repeatedly check adjacent graphs for newly solvable DAGs until no more
        are found.
        """
        if self.all_dags:
            adjacent_to_dags = self._get_adjacent_to_dags()
            for dag in self.all_dags:
                self._update_instance(dag)
            adjacent_dags = self._extract_dags(
                adjacent_to_dags
                )
            while adjacent_dags:
                for dag in adjacent_dags:
                    self._update_instance(dag)
                adjacent_to_dags = self._get_adjacent_to_dags()
                adjacent_dags = self._extract_dags(
                    adjacent_to_dags
                    )

    @property
    def all_dags(self) -> set[GraphWrapper]:
        """
        :return: A set of all DAG instances
        """
        all_dags = self._extract_dags(self.graph_wrappers)
        return all_dags

    def _extract_dags(
        self,
        graphs: Iterable[GraphWrapper]
            ) -> set[GraphWrapper]:
        """
        Extract all DAGs in an iterable

        :param graphs: An iterable of GraphWrapper elements
        :return: A set with all DAGs in the iterable
        """
        dags = set()
        for graph in graphs:
            graph.known_symbols_setter(self.known_symbols_map)
            if graph.is_dag:
                dags.add(graph)
        return dags

    def _get_adjacent_to_dags(self) -> set[GraphWrapper]:
        """
        :return: A set of graphs adjacent to the currently solvable DAGs.
        """
        adjacent_graphs = []
        for graph_i in self.all_dags:
            adjacent_graphs_expr_i \
                = self.graph_expr_to_dependency[graph_i.expr]
            adjacent_graphs_i = [
                self.expr_to_graph[graph_expr]
                for graph_expr in adjacent_graphs_expr_i
                ]
            for graph in adjacent_graphs_i:
                adjacent_graphs.append(graph)
        return set(adjacent_graphs)

    def _update_instance(self, dag: GraphWrapper) -> None:
        """Update the known symbols and solved expressions using a DAG's
        solution.

        :param dag: A GraphWrapper whose graph is a DAG.
        """
        solved_symbols_map = dag.get_symbol_to_values()
        self.known_symbols_map.update(solved_symbols_map)
        self.solved_exprs.add(dag.expr)

    @property
    def expr_to_graph(self) -> dict[sp.Expr, GraphWrapper]:
        """
        :return: Return a mapping from each expression to its GraphWrapper.
        """
        expr_to_graph = {}
        for graph in self.graph_wrappers:
            expr_to_graph[graph.expr] = graph
        return expr_to_graph

    @property
    def graph_wrappers(self) -> set[GraphWrapper]:
        """
        :return: A a set of GraphWrapper instances, one for each expression.
        """
        graph_wrappers = set()
        for expr in self.expressions:
            graph_wrapper = GraphWrapper(expr, self.known_symbols_map)
            graph_wrappers.add(graph_wrapper)
        return graph_wrappers

    @property
    def graph_expr_to_dependency(self) -> \
            dict[sp.Expr, set[sp.Symbol]]:
        """
        :return: A map where each key is an expression represented by a
        GraphWrapper. Its value is the set of other expressions whose graphs
        share at least one unknown
        symbol with it.
        """
        graph_expr_to_dependency = {}
        for graph_wrapper_i in self.graph_wrappers:
            graph_expr_i = graph_wrapper_i.expr
            graph_expr_to_dependency[graph_expr_i] = set()
            graph_expr_i_dependencies = graph_expr_to_dependency[graph_expr_i]
            unknown_symbols_i: set = graph_wrapper_i.unknown_symbols
            for graph_wrapper_j in self.graph_wrappers:
                if graph_wrapper_i.expr == graph_wrapper_j.expr:
                    continue
                graph_expr_j = graph_wrapper_j.expr
                unknown_symbols_j: set = graph_wrapper_j.unknown_symbols
                common_unknown_symbols = unknown_symbols_i.intersection(
                    unknown_symbols_j
                )
                if common_unknown_symbols:
                    graph_expr_i_dependencies.add(graph_expr_j)
        return graph_expr_to_dependency
