import sympy as sp
import numpy as np
import igraph as ig

from src.cixerlab.model.expr_analyzer \
    import ExpressionAnalyzer, Solution
from src.cixerlab.helpers.errors_helper import TypeNotExpected


class GraphWrapper:
    """Wraps graph-based expression analysis and substitution."""
    def __init__(
        self,
        expr: sp.Expr,
        known_symbols_map: dict[sp.Symbol, np.ndarray],
    ) -> None:
        """Initialize a graph wrapper.

        :param expr: The SymPy expression that represents the program.
        :param known_symbols_map: A mapping whose keys are SymPy symbols and
            whose values are vectors with possible values. These
            values must be compatible with SymPy's solve function and may
            be Python primitives, NumPy values, or SymPy values.
        """
        self.expr = expr
        self.known_symbols_map = known_symbols_map

    @property
    def is_dag(self) -> bool:
        """Determine whether the graph is
        a directed acyclic graph (DAG).

        :return: True if the graph is a DAG;
            False otherwise.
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
        :return: The symbols whose values are unknown.
        """
        return self.expr_analyzer.unknown_symbols

    @property
    def solution(self) -> Solution:
        """
        :return: Solution object produced by the expression analyzer.
        """
        return self.expr_analyzer.solution

    @property
    def formatted_symbol_to_dependency(
        self
            ) -> dict[str, list[str]]:
        """Return the formatted symbol-to-dependency mapping.

        Each key is a symbol represented as a string, and each value is a list
        of its dependencies, also represented as strings. These dependencies
        are required to calculate the solution expression. The list is empty
        when a symbol has no dependencies.
        """
        return self.expr_analyzer.formatted_symbol_to_dependency

    @property
    def expr_analyzer(self) -> ExpressionAnalyzer:
        """
        :return: Expression analyzer object used for this graph wrapper.
        """
        return ExpressionAnalyzer(self.expr, self.known_symbols_map)

    def known_symbols_setter(
        self,
        known_symbols_map: dict[sp.Symbol, np.ndarray]
            ) -> None:
        """Set the known-symbols mapping.

        :param known_symbols_map: The new mapping of known symbols to values.
        """
        self.known_symbols_map = known_symbols_map

    def get_symbol_to_values(self) -> dict[sp.Symbol, np.ndarray]:
        """
        Return symbol to value property adding exceptions for limit cases
        of use.

        :raises RuntimeError: The graph object is not a DAG
        :raises RuntimeError: A general error in the substitution process
        :return: A mapping from symbols to their possible values.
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
        :return: A map where the key is a solved SymPy symbol
            and its value is a vector of SymPy expressions
            substituted which numerical value satisfy
            the general solution in its isolated original expression.
        """
        symbol_to_substitution = {}
        for symbol, solutions in self.solution.symbol_to_solutions.items():
            if symbol in self.known_symbols_map:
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
        """Calculate substitutions for a solution expression.

        :param solution_expr: The solution expression to substitute values
            into.
        :return: A NumPy flat iterator containing all calculated substitutions.
        """
        dependencies \
            = list(self.solution.solution_to_dependencies[solution_expr])
        subs_shape = [self.known_symbols_map[dep].size for dep in dependencies]
        subs = np.empty(subs_shape, dtype=object)
        for sub_idx in np.ndindex(subs.shape):
            dependency_to_val = {}
            for idx, size in enumerate(sub_idx):
                dep = dependencies[idx]
                dep_val = self.known_symbols_map[dep].flat[size]
                dependency_to_val[dep] = dep_val
            substitution = solution_expr.subs(dependency_to_val)
            subs[sub_idx] = substitution
        formatted_subs = subs.flat
        return formatted_subs
