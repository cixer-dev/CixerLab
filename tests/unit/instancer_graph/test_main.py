import sympy as sp
import numpy as np

from src.model.instancer_graph.expression_graph.main \
    import GraphWrapper
from src.model.instancer_graph.main import InstancerGraph

a, b, c, d, e, x = sp.symbols("a b c d e x")
known_symbols = {
    a: np.array([-1], dtype=object),
    b: np.array([sp.Rational(1, 2)], dtype=object),
    c: np.array([sp.pi], dtype=object)
    }

expr_1 = d - a * b * c
expr_2 = e + e - (10 * c) ** b
expr_3 = x - d
system_of_equations = (
    expr_1,
    expr_2,
    expr_3
)

graph_1 = GraphWrapper(expr_1, known_symbols)
graph_2 = GraphWrapper(expr_2, known_symbols)
graph_3 = GraphWrapper(expr_3, known_symbols)
graphs = {
    graph_1,
    graph_2,
    graph_3
}

instancer_graph = InstancerGraph(
    known_symbols,
    system_of_equations
)


def test_graph_wrapper_prop() -> None:
    """
    Test type of graph wrapper property
    """
    for graph in instancer_graph.graph_wrappers:
        assert isinstance(graph, GraphWrapper)


def test_expr_to_graph_prop() -> None:
    """
    Test type of graph and if has all the system equations as keys.
    """
    for expr, graph in instancer_graph.expr_to_graph.items():
        assert expr in system_of_equations and isinstance(graph, GraphWrapper)


def test_graph_exprs_to_dependencies_prop() -> None:
    """
    Test if all needed expressions dependencies are listed in
    the property.
    """
    instancer_graph.graph_expr_to_dependency
    exprs_to_dependency = {
        expr_1: [expr_3],
        expr_2: [],
        expr_3: [expr_1]
    }
    assert exprs_to_dependency == instancer_graph.graph_expr_to_dependency


def test_extract_all_dags() -> None:
    """
    Test the dag extraction of all DAGs in the instance graph object.
    """
    solvable_equations = {
        expr_1,
        expr_2
    }
    for dag in instancer_graph.all_dags:
        assert isinstance(dag, GraphWrapper)
        assert dag.is_dag is True
        assert dag.expr in solvable_equations


def test_extract_dags() -> None:
    dags = {
        graph_1,
        graph_2
        }
    extracted_dags = instancer_graph._extract_dags(graphs)
    assert dags == extracted_dags


def test_get_adjacent_to_dags() -> None:
    """
    Test that obtention of all graph adjacent to the DAGs method.
    """
    expr_of_graph_adjacent_to_dags = {
        expr_3
    }
    adjacent_to_dags_expression = set(
        [
            graph.expr
            for graph in instancer_graph._get_adjacent_to_dags()
        ]
        )
    assert expr_of_graph_adjacent_to_dags == adjacent_to_dags_expression


def test_update_instance() -> None:
    """
    Test update instance method.
    """
    instancer_graph._update_instance(graph_1)
    known_symbols.update({d: - sp.pi / 2})
    solved_exprs = {expr_1}
    assert solved_exprs == instancer_graph.solved_exprs
    assert known_symbols == instancer_graph.known_symbols


def test_solve_solvable_symbols() -> None:
    """
    Test if the instance can obtain all unknown symbols
    """
    new_known_symbols = {
        d: np.array([- sp.pi / 2]),
        e: np.array([((10 * sp.pi) ** sp.Rational(1, 2)) * sp.Rational(1, 2)]),
        x: np.array([- sp.pi / 2])
    }
    all_known_symbols = known_symbols.copy()
    all_known_symbols.update(new_known_symbols)
    instancer_graph.solve_solvable_symbols()
    print(instancer_graph.known_symbols)
    assert all_known_symbols == instancer_graph.known_symbols
    assert set(system_of_equations) == instancer_graph.solved_exprs
