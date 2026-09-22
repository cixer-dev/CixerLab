from typing import Mapping

import igraph as ig
import sympy as sp

from src.model.instancer_graph.equation_graphs.equation_analyzer \
    import EquationAnalyzer
from src.model.helpers import debug_helpers as debug


class EquationGraphWrapper:
    def __init__(
        self,
        eq: sp.Expr,
        known_vars_map: Mapping[str, sp.Number],
    ) -> None:
        self.eq = eq
        self.known_vars_map = known_vars_map
        eq_analyzer = EquationAnalyzer(eq, known_vars_map)

        self.unknown_vars = eq_analyzer.unknown_vars
        self.dependency_map = eq_analyzer.dependency_map
        self.solved_eqs_map = eq_analyzer.solved_eqs_map
        self.source_graph \
            = ig.Graph.ListDict(self.dependency_map, directed=True)
        self.is_dag = self.source_graph.is_dag()

        debug.print_attribute("DAG condition", self.get_solved_vars_map)

    def get_solved_vars_map(self) -> dict[str, sp.Expr]:
        if not self.is_dag:
            raise RuntimeError("Cannot solve a non-DAG graph.")

        try:
            solved_vars_map = self.find_numerical_solutions()
            return solved_vars_map
        except Exception as exc:
            raise RuntimeError(
                f"Failed to substitute values into expression {self.eq!r}."
            ) from exc

    def find_numerical_solutions(self) -> dict[str, sp.Expr]:
        solved_vars_map = {}
        for unknown_var, solutions_expr in self.solved_eqs_map.items():
            numerical_solutions = []
            for solution_expr in solutions_expr:
                numeric_solution = solution_expr.subs(self.known_vars_map)
                numerical_solutions.append(numeric_solution)
                if not isinstance(numeric_solution, sp.Expr):
                    raise TypeError(
                        f"The numeric solution has "
                        f"{type(numeric_solution)} type."
                        f"Expected type is SymPy.Expression"
                        )
            solved_vars_map[unknown_var] = numerical_solutions
        return solved_vars_map
