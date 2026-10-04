import numpy as np
import sympy as sp


class Solution:
    def __init__(
        self,
        expression: sp.Expr,
        excluded_symbols: set[sp.Symbol],
    ):
        self.expression = expression
        self.excluded_symbols = excluded_symbols

    @property
    def symbol_to_solutions(self) -> dict[sp.Symbol, np.ndarray]:
        """
        A map where each key is a symbol and its value is an
        ndarray with the given solutions for the expression.

        :rtype: dict[sp.Symbol, np.ndarray]
        """
        symbol_to_solutions = {}

        for symbol in self.expression.free_symbols:
            if symbol in self.excluded_symbols or not isinstance(
                symbol,
                sp.Symbol
            ):
                continue
            solutions = sp.solve(
                self.expression,
                symbol
            )
            solutions_array = np.array(solutions, dtype=object)
            symbol_to_solutions[symbol] = solutions_array
        return symbol_to_solutions

    @property
    def solution_to_dependencies(self) -> dict[sp.Expr, np.ndarray]:
        """
        A map where each key is a solution expression and its value
        is an ndarray of the dependencies of each symbol in the expression

        :rtype: dict[sp.Symbol, np.ndarray]
        """
        solution_to_dependencies = {}
        for solutions in self.symbol_to_solutions.values():
            dependencies = np.empty(solutions.shape, dtype=object)
            for index in np.ndindex(solutions.shape):
                solution = solutions[index]
                if isinstance(solution, sp.Expr):
                    dependencies[index] = list(solution.free_symbols)
                else:
                    raise TypeError(
                        f"Solution need to be a SymPy Expression, "
                        f"not a {type(dependencies)!r}"
                        )
                solution_to_dependencies[solution] = dependencies[index]
        return solution_to_dependencies

    @property
    def symbol_to_dependencies(self) -> dict[sp.Symbol, np.ndarray]:
        """
        A map where each key is a symbol and its value is an ndarray of the
        dependencies of each symbol in the expression. Each dependency is
        a list[sp.Symbol].

        :rtype: dict[sp.Symbol, np.ndarray]
        """
        symbol_to_dependencies = {}
        for symbol, solutions in self.symbol_to_solutions.items():
            dependencies = np.empty(solutions.shape, dtype=object)
            for index in np.ndindex(solutions.shape):
                solution = solutions[index]
                if isinstance(solution, sp.Expr):
                    dependencies[index] = list(solution.free_symbols)
                else:
                    raise TypeError(
                        f"Solutions needs to be a SymPy expression, "
                        f"not a {type(solution)!r}"
                    )
            symbol_to_dependencies[symbol] = dependencies
        return symbol_to_dependencies
