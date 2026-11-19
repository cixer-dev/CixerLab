import sympy as sp
import numpy as np

from src.cixerlab.model.solution \
    import Solution


class ExpressionAnalyzer:
    """Analyze and solve a mathematical expression represented by SymPy."""

    def __init__(
        self,
        expression: sp.Expr,
        known_symbols_map: dict[sp.Symbol, np.ndarray],
    ) -> None:
        """Initialize an expression analyzer.

        :param expression: The SymPy expression to analyze.
        :param known_symbols_map: A mapping whose keys are known symbols and
            whose values are vectors containing values compatible with SymPy
            numbers.
        """

        self.expr = expression
        self.known_symbols_map = known_symbols_map
        self.known_symbols = set(known_symbols_map)

    @property
    def unknown_symbols(self) -> set[sp.Symbol]:
        """
        :return: A set with the symbols that do not have a defined value
        """
        return self.symbols_in_expr.difference(self.known_symbols)

    @property
    def symbols_in_expr(self) -> set[sp.Symbol]:
        """
        :return: A set that contains all symbols in the expression
        """
        return set([
            symbol
            for symbol in self.expr.free_symbols
            if isinstance(symbol, sp.Symbol)])

    @property
    def solution(self) -> Solution:
        """
        :return: An instance of the Solution class initialized with
        the known symbols.
        """
        return Solution(self.expr, self.known_symbols)

    @property
    def formatted_symbol_to_dependency(self) \
            -> dict[str, list[str]]:
        """
        :return: A mapping where each key is a symbol and its value is a list
            of dependencies. Each dependency is a string.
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
