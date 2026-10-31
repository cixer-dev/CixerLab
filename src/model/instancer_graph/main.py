from typing import Iterable

import sympy as sp
import numpy as np

from src.model.instancer_graph.graph_wrapper.main \
    import GraphWrapper


class InstancerGraph():
    """
    Main graph that processes the global graph topological sorting, solving
    and business logic.
    """
    def __init__(
        self,
        known_symbols_map: dict[sp.Symbol, np.ndarray],
        expressions: Iterable[sp.Expr]
    ):
        """
        Initialize the class.

        :param known_symbols: A map in which each key is a known symbol and
            each value is an n-dimensional NumPy array containing SymPy Number
            instances with defined values.
        :param expressions: An iterable of SymPy expressions containing the
            symbols to be discovered.
        """
        self.known_symbols = known_symbols_map
        self.expressions = expressions
        self.solved_exprs = set()

    def solve_solvable_symbols(self) -> None:
        """
        Solve for all unknown symbols that can be discovered from the
        expressions. Update attributes in the object according to the
        new symbols.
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
        A set of all DAG instances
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
            graph.update_known_symbols(self.known_symbols)
            if graph.is_dag:
                dags.add(graph)
        return dags

    def _get_adjacent_to_dags(self) -> set[GraphWrapper]:
        """
        Return graphs adjacent to the current DAGs.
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
        """Update the instance status using a new DAG solution"""
        solved_symbols_map = dag.get_symbol_to_substitution()
        self.known_symbols.update(solved_symbols_map)
        self.solved_exprs.add(dag.expr)

    @property
    def expr_to_graph(self) -> dict[sp.Expr, GraphWrapper]:
        """
        Return a mapping from each expression to its graph wrapper.
        """
        expr_to_graph = {}
        for graph in self.graph_wrappers:
            expr_to_graph[graph.expr] = graph
        return expr_to_graph

    @property
    def graph_wrappers(self) -> list[GraphWrapper]:
        """
        An array with instances of GraphWrapper
        or each system expression
        """
        graph_wrappers = []
        for expr in self.expressions:
            graph_wrapper = GraphWrapper(expr, self.known_symbols)
            graph_wrappers.append(graph_wrapper)
        return graph_wrappers

    @property
    def graph_expr_to_dependency(self) -> \
            dict[sp.Expr, set[sp.Symbol]]:
        """
        A map where each key is the graph expression attribute
        in graph wrappers and its value is a set of each
        graph wrapper expression attribute that has common unknown
        symbols.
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
