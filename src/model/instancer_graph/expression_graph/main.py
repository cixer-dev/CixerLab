import igraph as ig
import sympy as sp

from src.model.instancer_graph.expression_graph.expr_analyzer \
    import ExpressionAnalyzer
from src.model.helpers import debug_helpers as debug


class GraphWrapper:
    def __init__(
        self,
        expr: sp.Expr,
        known_symbols_map: dict[sp.Expr, list[sp.Number]],
    ) -> None:
        self.expr = expr
        self.known_symbols_map = known_symbols_map
        expr_analyzer = ExpressionAnalyzer(expr, known_symbols_map)

        self.unknown_symbols = expr_analyzer.unknown_symbols
        self.dependency_map = expr_analyzer.dependency_map
        self.solved_exprs_map = expr_analyzer.solved_exprs_map
        self.graph_expr_to_dependency = expr_analyzer.graph_expr_to_dependency

        debug.print_attribute("is_dag", self.is_dag)

    def get_expr_to_substitution(self) -> dict[sp.Expr, list[sp.Number]]:
        """
        Substitute and simplify all solutions for the object expression

        :raises RuntimeError: The graph object is non DAG
        :raises RuntimeError: A general error in substitution process
        :return: A map where the key is an new solved symbol
        and the value is a list with all its solutions
        :rtype: dict[sp.Expr, list[sp.Number]]
        """
        if not self.is_dag:
            raise RuntimeError("Cannot solve a non-DAG graph.")
        if not self.unknown_symbols:
            return {}
        try:
            return self.symbol_to_values
        except Exception:
            raise RuntimeError(
                f"Failed to substitute values into expression {self.expr!r}."
            )

    @property
    def symbol_to_values(self) -> dict[sp.Expr, list[sp.Number]]:
        """
        A map where the key is a solved symbol and the value is a
        list of SymPy Numbers that solve the expression.

        :rtype: dict[sp.Expr, list[sp.Number]]
        """
        expr_to_substitution = {}
        for unknown_symbol, solution_exprs in self.solved_exprs_map.items():
            all_symbol_solutions \
                = self.dependency_map[unknown_symbol]
            numerical_solutions = []
            for index, solution_expr in enumerate(solution_exprs):
                solution_dependencies = all_symbol_solutions[index]
                dependencies_value = {}
                for dependency in solution_dependencies:
                    if index < len(self.known_symbols_map[dependency]):
                        dependencies_value[dependency] \
                            = self.known_symbols_map[dependency][index]
                    else:
                        dependencies_value[dependency] \
                            = self.known_symbols_map[dependency][-1]
                numerical_solution = solution_expr.subs(dependencies_value)
                if not isinstance(numerical_solution, sp.Number):
                    RuntimeError(
                        f"{numerical_solution!r} is an invalid solution."
                    )
                numerical_solutions.append(numerical_solution)
            expr_to_substitution[unknown_symbol] = numerical_solutions
        return expr_to_substitution

    @property
    def is_dag(self) -> bool:
        """
        Determine if the graph is a DAG (Directed Acyclic Graph) or not

        :return: True is is DAG or null and False otherwise
        :rtype: bool
        """
        if self.unknown_symbols:
            self.source_graph \
                = ig.Graph.ListDict(
                    self.graph_expr_to_dependency, directed=True
                    )
            return self.source_graph.is_dag()
        else:
            return False
