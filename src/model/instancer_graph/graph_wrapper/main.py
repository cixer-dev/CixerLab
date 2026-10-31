import sympy as sp
import numpy as np
import igraph as ig

from src.model.instancer_graph.graph_wrapper.expr_logic.expr_analyzer \
    import ExpressionAnalyzer, Solution
from src.model.helpers.errors_helper import TypeNotExpected


class GraphWrapper:
    """Wraps graph-based expression analysis and substitution."""
    def __init__(
        self,
        expr: sp.Expr,
        known_symbols_map: dict[sp.Symbol, np.ndarray],
    ) -> None:
        """
        Initialize the class.

        :param expr: The expression that represents the graph.
        :param known_symbols_map: A map in which each key is a known symbol and
            each value is an n-dimensional NumPy array containing SymPy Number
            instances with defined values.
        """
        self.expr = expr
        self.known_symbols = known_symbols_map

    @property
    def is_dag(self) -> bool:
        """
        Determine if the graph is a DAG (Directed Acyclic Graph) or not.

        :return: True if it is a DAG or null, and False otherwise.
        """
        if self.unknown_symbols:
            self.source_graph \
                = ig.Graph.ListDict(
                    self.formatted_symbol_to_dependency, directed=True
                    )
            return self.source_graph.is_dag()
        else:
            return False

    @property
    def unknown_symbols(self) -> set[sp.Symbol]:
        """
        Return the symbols whose values are unknown.
        """
        return self.expr_analyzer.unknown_symbols

    @property
    def solution(self) -> Solution:
        """
        Return the solution produced by the expression analyzer.
        """
        return self.expr_analyzer.solution

    @property
    def formatted_symbol_to_dependency(
        self
            ) -> dict[str, list[str]]:
        """
        Return the smallest formatted mapping of symbols to
        their dependencies.
        """
        return self.expr_analyzer.formatted_symbol_to_dependency

    @property
    def expr_analyzer(self) -> ExpressionAnalyzer:
        """
        Return the expression analyzer for this graph wrapper.
        """
        return ExpressionAnalyzer(self.expr, self.known_symbols)

    def update_known_symbols(
        self,
        known_symbols_map: dict[sp.Symbol, np.ndarray]
            ) -> None:
        """
        Set new value for known symbols attribute.

        :param known_symbols: A new map for known symbols which
            each key is a known symbol and
            each value is an n-dimensional NumPy array containing a
            SymPy Expression instances with defined values.
        """
        self.known_symbols = known_symbols_map

    def get_symbol_to_substitution(self) -> dict[sp.Symbol, np.ndarray]:
        """
        Substitute and simplify all solutions for the object expression

        :raises RuntimeError: The graph object is not a DAG
        :raises RuntimeError: A general error in the substitution process
        :return: A map where the key is a new solved symbol
        and the value is an ndarray with all solutions
        """
        if not self.is_dag:
            raise RuntimeError("Cannot solve a non-DAG.")
        if not self.unknown_symbols:
            return {}
        try:
            return self.symbol_to_values
        except Exception:
            raise RuntimeError(
                f"Failed to substitute values into expression {self.expr!r}."
            )

    @property
    def symbol_to_values(self) -> dict[sp.Symbol, np.ndarray]:
        """
        A map where the key is a solved symbol and the value is
        an array of SymPy expressions providing the solution.
        """
        symbol_to_substitution = {}
        for symbol, solutions in self.solution.symbol_to_solutions.items():
            if symbol in self.known_symbols:
                continue

            all_substitutions = []
            for solution_expr in solutions:
                if not isinstance(solution_expr, sp.Expr):
                    raise TypeNotExpected(
                        "Solution expression",
                        solution_expr,
                        sp.Expr
                    )
                substitutions = self._calc_substitutions(solution_expr)
                for sub in substitutions:
                    all_substitutions.append(sub)
            symbol_to_substitution[symbol] = np.array(all_substitutions)
        return symbol_to_substitution

    def _calc_substitutions(self, solution_expr) -> np.flatiter:
        """
        Calculate all the possible substitutions for the given solution
        expression based at the known symbols value.

        :param solution_expr: Solution expression for all the substitutions.
        :return: A NumPy Flatiter that contains inside all substitutions found.
        """
        dependencies \
            = list(self.solution.solution_to_dependencies[solution_expr])
        subs_shape = [self.known_symbols[dep].size for dep in dependencies]
        subs = np.empty(subs_shape, dtype=object)
        for sub_idx in np.ndindex(subs.shape):
            dependency_to_val = {}
            for idx, size in enumerate(sub_idx):
                dep = dependencies[idx]
                dep_val = self.known_symbols[dep].flat[size]
                dependency_to_val[dep] = dep_val
            substitution = solution_expr.subs(dependency_to_val)
            subs[sub_idx] = substitution
        formatted_subs = subs.flat
        return formatted_subs
