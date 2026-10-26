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
        """
        return Solution(self.expr, self.known_symbols)

    @property
    def formatted_symbol_to_dependency(self) \
            -> dict[str, list[list[str]]]:
        """
        A map where each key is a symbol and its value is a list of
        dependencies. Each dependency is of string type.
        """
        formatted_symbol_to_dependency = {}
        for symbol, dependencies in \
                self.solution.symbol_to_dependencies.items():
            symbol = str(symbol)
            dependencies = [
                str(dep) for dep in dependencies if dep in self.unknown_symbols
            ]
            formatted_symbol_to_dependency[symbol] = dependencies
        return formatted_symbol_to_dependency
