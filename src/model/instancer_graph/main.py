from typing import Iterable

import igraph as ig
import sympy as sp
import numpy as np

from src.model.instancer_graph.expression_graph.main \
    import GraphWrapper
import src.model.helpers.debug_helpers as debug


class InstancerGraph(ig.Graph):
    """Main graph that processes the global graph topological sorting, solving
    and business logic."""
    def __init__(
        self,
        known_symbols: dict[sp.Symbol, np.ndarray],
        expressions: tuple[sp.Expr, ...]
    ):
        """
        Initialize the class.

        :param known_symbols: A map in which each key is a known symbol and
        each value is an n-dimensional NumPy array containing SymPy Number
        instances with defined values.
        :type known_symbols: dict[sp.Expr, np.ndarray]
        :param expressions: A tuple of SymPy expressions containing the symbols
        to be discovered.
        :type expressions: tuple[sp.Expr, ...]
        """

        self.known_symbols = known_symbols
        self.expressions = expressions
        self.solved_exprs = set()
        self.solve_solvable_symbols()

        debug.print_attributes(
            {
                "Expression to graph": self.expr_to_graph,
                "Known symbols": self.known_symbols,
                "Solved expressions": self.solved_exprs
            }
        )

    @property
    def graph_wrappers(self) -> list[GraphWrapper]:
        """
        An array with instances of GraphWrapper
        for each system expression

        :rtype: list[GraphWrapper]
        """
        graph_wrappers = []
        for expr in self.expressions:
            graph_wrapper = GraphWrapper(expr, self.known_symbols)
            graph_wrappers.append(graph_wrapper)
        return graph_wrappers

    @property
    def expr_to_graph(self) -> dict[sp.Expr, GraphWrapper]:
        expr_to_graph = {}
        for graph in self.graph_wrappers:
            expr_to_graph[graph.expr] = graph
        return expr_to_graph

    @property
    def graph_expr_to_dependency(self) -> \
            dict[sp.Expr, list[sp.Expr]]:
        """
        A map where each key is the graph expression attribute
        in graph_wrappers and its value is an array of each
        graph wrapper expression attribute that has common unknown
        symbols.

        :rtype: dict[sp.Expr, list[sp.Expr]]
        """
        graph_expr_to_dependency = {}
        for graph_wrapper_i in self.graph_wrappers:
            graph_expr_i = graph_wrapper_i.expr
            graph_expr_to_dependency[graph_expr_i] = []
            graph_expr_i_dependencies = graph_expr_to_dependency[graph_expr_i]
            unknown_symbols_i: set = graph_wrapper_i.unknown_symbols
            for graph_wrapper_j in self.graph_wrappers:
                # A graph cannot depend on itself. It produces cyclic errors.
                if graph_wrapper_i == graph_wrapper_j:
                    continue

                graph_expr_j = graph_wrapper_j.expr
                unknown_symbols_j: set = graph_wrapper_j.unknown_symbols
                common_unknown_symbols = unknown_symbols_i.intersection(
                    unknown_symbols_j
                )
                if common_unknown_symbols:
                    graph_expr_i_dependencies.append(graph_expr_j)
        return graph_expr_to_dependency

    @property
    def all_dag_graphs(self) -> set[GraphWrapper]:
        """
        A set of all DAG instances

        :rtype: set[GraphWrapper]
        """
        all_dag_graphs = self._extract_dag_graphs(self.graph_wrappers)
        return all_dag_graphs

    def _extract_dag_graphs(
        self,
        graphs: Iterable[GraphWrapper]
            ) -> set[GraphWrapper]:
        """
        Extract all DAGs in an iterable

        :param graphs: An iterable of GraphWrapper elements
        :type graphs: Iterable[GraphWrapper]
        :return: A set with all DAGs in the iterable
        :rtype: set[GraphWrapper]
        """
        dag_graphs = set([graph for graph in graphs if graph.is_dag])
        return dag_graphs

    def _get_adjacent_to_dag_graphs(self) -> set[GraphWrapper]:
        adjacent_graphs = []
        for graph_i in self.all_dag_graphs:
            adjacent_graphs_expr_i \
                = self.graph_expr_to_dependency[graph_i.expr]
            adjacent_graphs_i = [
                self.expr_to_graph[graph_expr]
                for graph_expr in adjacent_graphs_expr_i
                ]
            for graph in adjacent_graphs_i:
                adjacent_graphs.append(graph)
        return set(adjacent_graphs)

    def solve_solvable_symbols(self) -> None:
        """
        Solve for all unknown symbols that can be discovered from the
        expressions. Update attributes in the object according to the
        new symbols.
        """
        if self.all_dag_graphs:
            adjacent_to_dag_graphs = self._get_adjacent_to_dag_graphs()
            try:
                for dag_graph in self.all_dag_graphs:
                    self._update_instance(dag_graph)
                adjacent_dag_graphs = self._extract_dag_graphs(
                    adjacent_to_dag_graphs
                    )
                while adjacent_dag_graphs:
                    for dag_graph in adjacent_dag_graphs:
                        self._update_instance(dag_graph)
                    adjacent_to_dag_graphs = self._get_adjacent_to_dag_graphs()
                    adjacent_dag_graphs = self._extract_dag_graphs(
                        adjacent_to_dag_graphs
                        )
            except Exception:
                raise

    def _update_instance(self, dag_graph: GraphWrapper) -> None:
        """Update the instance status using a new DAG solution"""
        solved_symbols_map = dag_graph.get_symbol_to_substitution()
        self.known_symbols.update(solved_symbols_map)
        self.solved_exprs.add(dag_graph.expr)
