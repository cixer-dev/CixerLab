from typing import Iterable

import igraph as ig
import sympy as sp

from src.model.instancer_graph.expression_graph.main \
    import GraphWrapper
import src.model.helpers.debug_helpers as debug


class InstancerGraph(ig.Graph):
    """Main graph that process the global graph topological sorting, solving
    and business logic."""
    def __init__(
        self,
        known_symbols: dict[sp.Expr, list[sp.Number]],
        expressions: tuple[sp.Expr, ...]
    ):
        """
        Class initializer.

        :param known_symbols:
        The symbols introduced by the user parsed in SymPy format
        with defined values.
        :type known_symbols: dict[sp.Expr, list[sp.Number]]
        :param expressions:
        The SymPy Expressions that contains the symbols to discover.
        :type expressions: tuple[sp.Expr, ...]
        """
        self.known_symbols = known_symbols
        self.expressions = expressions
        self.solved_exprs = set()
        self.solve_solvable_symbols()
        self.graph_wrappers
        debug.print_attributes(
            (
                "self.known_symbols",
                "graph_wrappers",
                "graph_expr_to_dependency",
                "dag_graphs"
            ),
            (
                self.known_symbols,
                self.graph_wrappers,
                self.graph_expr_to_dependency,
                self.all_dag_graphs
            )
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
    def graph_expr_to_dependency(self) -> \
            dict[sp.Expr, list[sp.Expr]]:
        """
        An map where each key is the graph expression attribute
        in graph_wrappers and its value is an array with each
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
                # A graph cannot depend of itself. It produce cyclic errors.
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
        A set of all DAG graphs instances

        :rtype: set[GraphWrapper]
        """
        all_dag_graphs = self._extract_dag_graphs(self.graph_wrappers)
        return all_dag_graphs

    def _extract_dag_graphs(
        self,
        graphs: Iterable[GraphWrapper]
            ) -> set[GraphWrapper]:
        """
        Extract all DAG graphs in an iterable

        :param graphs: An iterable of GraphWrapper elements
        :type graphs: Iterable[GraphWrapper]
        :return: A set with all DAG graphs in the iterable
        :rtype: set[GraphWrapper]
        """
        dag_graphs = set([graph for graph in graphs if graph.is_dag])
        return dag_graphs

    def solve_solvable_symbols(self) -> None:
        """
        Solve all unknown symbols that can be discovered from the expressions
        Update attributes in the object according to the new symbols
        """
        while self.all_dag_graphs:
            try:
                for dag_graph in self.all_dag_graphs:
                    self._update_instance(dag_graph)
            except Exception:
                raise

    def _update_instance(self, dag_graph: GraphWrapper) -> None:
        """Update the instance status using a new DAG graph solution"""
        solved_symbols_map = dag_graph.get_expr_to_substitution()
        self.known_symbols.update(solved_symbols_map)
        self.solved_exprs.add(dag_graph.expr)
