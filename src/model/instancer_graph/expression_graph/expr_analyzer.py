"""Utilities for analyzing mathematical expression."""
import sympy as sp

import src.model.helpers.debug_helpers as debug


class ExpressionAnalyzer:
    """Analyze and solve a mathematical expression from LaTeX."""

    def __init__(
        self,
        expression: sp.Expr,
        known_values_map: dict[sp.Expr, list[sp.Number]],
    ) -> None:
        """Initialize an expression analyzer.

        :param expression: The expression in LaTeX format.
        :param known_values_map: A mapping between known symboliable names and
            their numeric values.
        """
        self.expr = expression
        self.known_symbols_map = known_values_map
        self.known_symbols = set(known_values_map)

        self.symbols_in_expr = self._get_exprsymbols()
        self.unknown_symbols = self.symbols_in_expr.difference(self.known_symbols)
        self.solved_exprs_map = self._solve_unknown_symbols()
        self.dependency_map = self._get_dependency_map()
        self.smallest_dependency_map: dict[sp.Expr, list[sp.Expr]] \
            = self._get_smallest_dependency_map()
        self.graph_expr_to_dependency = self._get_graph_expr_to_dependency()

        print("New expression was analyzed")
        debug.print_attributes(
            (
                "known_symbols_map",
                "known_symbols",
                "symbols_in_expr",
                "unknown_symbols",
                "solved_exprs_map",
                "dependency_map",
                "smallest_dependency_map",
                "graph_expr_to_dependency"
            ),
            (
                self.known_symbols_map,
                self.known_symbols,
                self.symbols_in_expr,
                self.unknown_symbols,
                self.solved_exprs_map,
                self.dependency_map,
                self.smallest_dependency_map,
                self.graph_expr_to_dependency
            )
        )

    def _get_exprsymbols(self) -> set[sp.Expr]:
        """Return all symboliables names found in the expression.

        :return: A set containing the names of all symbols.
        """
        return set([
            symbol
            for symbol in self.expr.free_symbols
            if isinstance(symbol, sp.Expr)])

    def _solve_unknown_symbols(self) -> dict[sp.Expr, list[sp.Expr]]:
        """Solve the expression for every unknown symboliable."""
        solved_exprs_map: dict[sp.Expr, list[sp.Expr]] = {}

        for symbol in self.expr.free_symbols:
            if symbol in self.known_symbols or not isinstance(symbol, sp.Expr):
                continue
            solutions = sp.solve(
                self.expr,
                symbol
            )
            solved_exprs_map[symbol] = solutions
        return solved_exprs_map

    def _get_dependency_map(self) -> dict[sp.Expr, list[list[sp.Expr]]]:
        dependency_map = {}
        for symbol, solutions in self.solved_exprs_map.items():
            all_symbol_dependencies = []
            for solution in solutions:
                solution_dependencies \
                    = [symbol for symbol in solution.free_symbols
                        if isinstance(symbol, sp.Expr)]
                all_symbol_dependencies.append(solution_dependencies)
            dependency_map[symbol] = all_symbol_dependencies
        return dependency_map

    def _get_smallest_dependency_map(self) -> dict[sp.Expr, list[sp.Expr]]:
        smallest_dependency_map = {}
        for symbol, dependencies in self.dependency_map.items():
            smallest_dependencies = next(iter(dependencies))
            for dependency in dependencies:
                if dependency == smallest_dependencies:
                    continue
                else:
                    actual_set_cardinality = len(dependency)
                    smallest_set_cardinality = len(smallest_dependencies)
                    if actual_set_cardinality < smallest_set_cardinality:
                        smallest_dependencies = dependencies
            smallest_dependency_map[symbol] = smallest_dependencies
        return smallest_dependency_map

    def _get_graph_expr_to_dependency(self) -> dict[sp.Expr, list[sp.Expr]]:
        self.unknown_symbols = self.symbols_in_expr.difference(self.known_symbols)
        graph_expr_to_dependency = {}
        for symbol, dependencies in self.smallest_dependency_map.items():
            symbol = str(symbol)
            dependencies = [
                str(dep) for dep in dependencies if dep in self.unknown_symbols
            ]
            graph_expr_to_dependency[symbol] = dependencies
        return graph_expr_to_dependency
