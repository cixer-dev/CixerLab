"""Utilities for analyzing mathematical equation."""
from typing import Mapping

import sympy as sp

import src.model.helpers.debug_helpers as debug


class EquationAnalyzer:
    """Analyze and solve a mathematical equation from LaTeX."""

    def __init__(
        self,
        equation: sp.Expr,
        known_values_map: Mapping[str, sp.Number],
    ) -> None:
        """Initialize an equation analyzer.

        :param equation: The equation in LaTeX format.
        :param known_values_map: A mapping between known variable names and
            their numeric values.
        """
        self.eq = equation
        self.known_vars_map = known_values_map
        self.known_vars = set(known_values_map)

        self.vars_in_eq = self._get_eq_vars()
        self.unknown_vars = self.vars_in_eq.difference(self.known_vars)
        self.solved_eqs_map = self._solve_unknown_vars()
        self.dependency_map: dict[str, list[str]] = self._get_dependency_map()

        print("New equation was analyzed")
        debug.print_attributes(
            (
                "known_vars_map",
                "known_vars",
                "vars_in_eq",
                "unknown_vars",
                "solved_eqs_map",
                "dependency_map"
            ),
            (
                self.known_vars_map,
                self.known_vars,
                self.vars_in_eq,
                self.unknown_vars,
                self.solved_eqs_map,
                self.dependency_map
            )
        )

    def _get_eq_vars(self) -> set[str]:
        """Return all variables names found in the equation.

        :return: A set containing the names of all vars.
        """
        return set([
            str(symbol)
            for symbol in self.eq.free_symbols
            ])

    def _solve_unknown_vars(self) -> dict[str, list[sp.Expr]]:
        """Solve the equation for every unknown variable."""
        solved_eqs_map: dict[str, list[sp.Expr]] = {}

        for symbol in self.eq.free_symbols:
            symbol_name = str(symbol)
            if symbol_name in self.known_vars:
                continue
            solutions = sp.solve(
                self.eq,
                symbol_name
            )
            solved_eqs_map[symbol_name] = solutions

        return solved_eqs_map

    def _get_dependency_map(self) -> dict[str, list[str]]:
        dependency_map = {}
        for var, solutions in self.solved_eqs_map.items():
            smallest_dependencies \
                = self._get_smallest_dependencies(solutions)
            dependency_map[var] = smallest_dependencies
        return dependency_map

    @staticmethod
    def _get_smallest_dependencies(solutions: list[sp.Expr]) -> list[str]:
        smallest_dependencies \
            = [str(symbol) for symbol in solutions[0].free_symbols]
        for solution in solutions:
            if solution == solutions[0]:
                continue
            else:
                actual_dependencies \
                    = [str(symbol) for symbol in solution.free_symbols]
                actual_set_cardinality = len(actual_dependencies)
                smallest_set_cardinality = len(smallest_dependencies)
                if actual_set_cardinality < smallest_set_cardinality:
                    smallest_dependencies = actual_dependencies
        return smallest_dependencies
