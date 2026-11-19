import sympy as sp

from src.cixerlab.helpers.errors_helper import TypeNotExpected


class Solution:
    """
    Solve an expression for its unknown symbols.
    """

    def __init__(
        self,
        expression: sp.Expr,
        known_symbols: set[sp.Symbol],
    ):
        """Initialize a solution for an expression.
        :param expression: The SymPy expression to solve.
        :param known_symbols: The symbols whose values are already known.
        """
        self.expression = expression
        self.known_symbols = known_symbols

    @property
    def symbol_to_solutions(self) -> dict[sp.Symbol, list[sp.Expr]]:
        """Return the solutions for each unknown symbol.

        :return: A mapping from each unknown symbol to a list of expressions
            that solve the input expression for that symbol.
        """
        symbol_to_solutions = {}

        for symbol in self.expression.free_symbols:
            if symbol in self.known_symbols:
                continue
            solutions = sp.solve(
                self.expression,
                symbol
            )
            symbol_to_solutions[symbol] = list(solutions)
        return symbol_to_solutions

    @property
    def solution_to_dependencies(self) -> dict[sp.Expr, set[sp.Symbol]]:
        """Return the symbols used by each solution expression.

        :return: A mapping from each solution expression to the set of symbols
            on which it depends.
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
    def symbol_to_dependencies(self) -> dict[sp.Expr, set[sp.Symbol]]:
        """Return the dependencies of each unknown symbol.

        :return: A mapping from each unknown symbol to the set of symbols used
            by its solution expressions.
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
