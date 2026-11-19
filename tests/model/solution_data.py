import sympy as sp


class SolutionData:
    def __init__(
        self,
        expr: sp.Expr,
        known_symbols: set[sp.Symbol],
        symbol_to_solutions: dict[sp.Symbol, list[sp.Expr]],
        solution_to_dependencies: dict[sp.Expr, set[sp.Symbol]],
        symbol_to_dependencies: dict[sp.Symbol, set[sp.Expr]],
    ) -> None:
        self.expr = expr
        self.known_symbols = known_symbols
        self.symbol_to_solutions = symbol_to_solutions
        self.solution_to_dependencies = solution_to_dependencies
        self.symbol_to_dependencies = symbol_to_dependencies
