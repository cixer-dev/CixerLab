import igraph as ig
import sympy as sp
import numpy as np

from src.model.instancer_graph.expression_graph.expr_logic.expr_analyzer \
    import ExpressionAnalyzer, Solution


class GraphWrapper:
    """Wraps graph-based expression analysis and substitution."""
    def __init__(
        self,
        expr: sp.Expr,
        known_symbols: dict[sp.Symbol, np.ndarray],
    ) -> None:
        """
        Initialize the class.

        :param expr: The expression that represents the graph.
        :type expr: sp.Expr
        :param known_symbols_map: A map in which each key is a known symbol and
            each value is an n-dimensional NumPy array containing SymPy Number
            instances with defined values.
        :type known_symbols_map: dict[sp.Symbol, np.ndarray]
        """
        self.expr = expr
        self.known_symbols = known_symbols

    @property
    def expr_analyzer(self) -> ExpressionAnalyzer:
        return ExpressionAnalyzer(self.expr, self.known_symbols)

    @property
    def unknown_symbols(self) -> set[sp.Symbol]:
        return self.expr_analyzer.unknown_symbols

    @property
    def solution(self) -> Solution:
        return self.expr_analyzer.solution

    @property
    def formatted_smallest_symbol_to_dependency(
        self
            ) -> dict[str, list[list[str]]]:
        return self.expr_analyzer.formatted_smallest_symbol_to_dependency

    def get_symbol_to_substitution(self) -> dict[sp.Symbol, np.ndarray]:
        """
        Substitute and simplify all solutions for the object expression

        :raises RuntimeError: The graph object is not a DAG
        :raises RuntimeError: A general error in the substitution process
        :return: A map where the key is a new solved symbol
        and the value is an ndarray with all solutions
        :rtype: dict[sp.Symbol, list[sp.Number]]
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

        :rtype: dict[sp.Symbol, np.ndarray]
        """
        symbol_to_substitution = {}
        for symbol, solution_to_dependencies in zip(
            self.solution.symbol_to_solutions,
            self.solution.solution_to_dependencies.items()
        ):
            solution_expr, dependencies = solution_to_dependencies
            numerical_solution_shape = []
            for dep in dependencies:
                possible_values = self.known_symbols[dep].size
                numerical_solution_shape.append(possible_values)
            numerical_solution = np.empty(
                numerical_solution_shape,
                dtype=object
                )
            for index in np.ndindex(numerical_solution.shape):
                dependency_to_value = {}

                for dependency, coordinate in zip(dependencies, index):
                    dependency_value \
                        = self.known_symbols[dependency].flat[coordinate]
                    dependency_to_value[dependency] = dependency_value

                numerical_value = solution_expr.subs(dependency_to_value)

                if isinstance(numerical_value, sp.Expr):
                    numerical_solution[index] = numerical_value
                else:
                    raise TypeError(
                        "Numerical value must be a SymPy expression. "
                        f"Got {numerical_value!r} of type "
                        f"{type(numerical_value)!r}."
                    )
            symbol_to_substitution[symbol] = numerical_solution
        return symbol_to_substitution

    @property
    def is_dag(self) -> bool:
        """
        Determine if the graph is a DAG (Directed Acyclic Graph) or not.

        :return: True if it is a DAG or null, and False otherwise.
        :rtype: bool
        """
        if self.unknown_symbols:
            self.source_graph \
                = ig.Graph.ListDict(
                    self.formatted_smallest_symbol_to_dependency, directed=True
                    )
            return self.source_graph.is_dag()
        else:
            return False

    def update_known_symbols(
        self,
        known_symbols: dict[sp.Symbol, np.ndarray]
            ) -> None:
        """
        Set new value for known symbols attribute.

        :param known_symbols: A new map for known symbols which
            each key is a known symbol and
            each value is an n-dimensional NumPy array containing SymPy Number
            instances with defined values.
        :type known_symbols: dict[sp.Symbol, np.ndarray]
        """
        self.known_symbols = known_symbols
