import sympy as sp
import numpy as np

from src.model.instancer_graph.expression_graph.expr_logic.solution \
    import Solution


class ExpressionAnalyzer:
    """Analyze and solve a mathematical expression from LaTeX."""

    def __init__(
        self,
        expression: sp.Expr,
        known_symbols_map: dict[sp.Symbol, np.ndarray],
    ) -> None:
        """Initialize an expression analyzer.

        :param expression: The SymPy expression to analyze.
        :param known_symbols_map: A mapping whose keys are known symbols
        and whose values are NumPy arrays containing SymPy numbers.
        """
        self.expr = expression
        self.known_symbols_map = known_symbols_map
        self.known_symbols = set(known_symbols_map)

    @property
    def unknown_symbols(self) -> set[sp.Symbol]:
        return self.symbols_in_expr.difference(self.known_symbols)

    @property
    def symbols_in_expr(self) -> set[sp.Symbol]:
        """
        A set that contains all symbols in the expression

        :rtype: set[sp.Symbol]
        """
        return set([
            symbol
            for symbol in self.expr.free_symbols
            if isinstance(symbol, sp.Symbol)])

    @property
    def solution(self) -> Solution:
        """
        An instance of the Solution class that represents data related
        to the algebraic solution of the expression

        :rtype: Solution
        """
        return Solution(self.expr, self.known_symbols)

    @property
    def smallest_symbol_to_dependency(self) \
            -> dict[sp.Symbol, list[sp.Symbol]]:
        """
        A map where each key is a symbol and its value is the list
        with the fewest unknown symbols of all

        :rtype: dict[sp.Symbol, list[sp.Expr]]
        """
        smallest_dependency_map: dict[sp.Symbol, list[sp.Symbol]] = {}
        for symbol, dependencies in \
                self.solution.symbol_to_dependencies.items():
            smallest_dependency = min(
                dependencies.flat,
                key=len
            )
            smallest_dependency_map[symbol] = list(smallest_dependency)
        return smallest_dependency_map

    @property
    def formatted_smallest_symbol_to_dependency(self) \
            -> dict[str, list[list[str]]]:
        """
        A map where each key is a symbol and its value is a list of
        dependencies. Each dependency is of string type.

        :rtype: dict[sp.Expr, list[list[str]]]
        """
        formatted_smallest_symbol_to_dependency = {}
        for symbol, dependencies in self.smallest_symbol_to_dependency.items():
            symbol = str(symbol)
            dependencies = [
                str(dep) for dep in dependencies if dep in self.unknown_symbols
            ]
            formatted_smallest_symbol_to_dependency[symbol] = dependencies
        return formatted_smallest_symbol_to_dependency
