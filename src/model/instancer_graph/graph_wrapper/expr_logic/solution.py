import sympy as sp

from src.model.helpers.errors_helper import TypeNotExpected


class Solution:
    def __init__(
        self,
        expression: sp.Expr,
        excluded_symbols: set[sp.Symbol],
    ):
        self.expression = expression
        self.excluded_symbols = excluded_symbols

    @property
    def symbol_to_solutions(self) -> dict[sp.Symbol, list[sp.Expr]]:
        """
        A map where each key is a symbol and its value is a
        list of expressions with the given solutions for the expression.
        """
        symbol_to_solutions = {}

        for symbol in self.expression.free_symbols:
            if symbol in self.excluded_symbols:
                continue
            solutions = sp.solve(
                self.expression,
                symbol
            )
            symbol_to_solutions[symbol] = list(solutions)
        return symbol_to_solutions

    @property
    def solution_to_dependencies(self) -> dict[sp.Expr, set[sp.Symbol]]:
        """
        A map where each key is a solution expression and its value
        is a list of the dependencies of each symbol in the expression
        """
        solution_to_dependencies = {}
        for solutions in self.symbol_to_solutions.values():
            for solution in solutions:
                if not isinstance(solution, sp.Expr):
                    raise TypeNotExpected(
                        "Solution",
                        solution,
                        sp.Expr
                    )
                else:
                    dependencies = solution.free_symbols
                    solution_to_dependencies[solution] = dependencies
        return solution_to_dependencies

    @property
    def symbol_to_dependencies(self) -> dict[sp.Symbol, set[sp.Symbol]]:
        """
        A map where each key is a symbol and its value is a set[Symbol]
        that contains each dependent symbol.
        """
        symbol_to_dependencies = {}
        for symbol, solutions in self.symbol_to_solutions.items():
            dependencies = set()
            for solution in solutions:
                if not isinstance(solution, sp.Expr):
                    raise TypeNotExpected(
                        "Solution",
                        solution,
                        sp.Expr
                    )
                else:
                    dependencies \
                        = dependencies.union(
                            self.solution_to_dependencies[solution]
                        )
            symbol_to_dependencies[symbol] = dependencies
        return symbol_to_dependencies
