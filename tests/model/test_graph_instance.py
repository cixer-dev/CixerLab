import pytest
import numpy as np
import sympy as sp

from src.cixerlab.model.instancer_graph import InstancerGraph
from tests.model.instance_data import InstanceData
from src.cixerlab.model.graph_wrapper import GraphWrapper


@pytest.fixture
def individual_linear_eq() -> InstanceData:
    """
    Return an instance of TestGraphData corresponding to an
    individual linear equation and its unknown symbols.
    """
    m, x, b = sp.symbols("m x b")
    known_symbols = {
        m: np.array([10]),
        b: np.array([sp.Rational(1, 4)])
    }
    linear_eq = m*x + b
    exprs = {linear_eq}
    expr_to_dep = {
        linear_eq: set()
    }
    solvable_exprs = {linear_eq}
    graph_1 = GraphWrapper(linear_eq, known_symbols)
    graphs = {graph_1}
    dags = graphs
    exprs_adjacent_to_dags = set()
    solvable_symbols = {x}
    solvable_symbols_to_val = {
        x: np.array([sp.Rational(-1, 40)])
    }
    test_expr = linear_eq
    test_dag = graph_1
    test_solved_symbols = solvable_symbols_to_val
    test_solved_exprs = solvable_exprs
    return InstanceData(
        known_symbols,
        exprs,
        expr_to_dep,
        solvable_exprs,
        graphs,
        dags,
        exprs_adjacent_to_dags,
        solvable_symbols,
        solvable_symbols_to_val,
        test_expr,
        test_dag,
        test_solved_symbols,
        test_solved_exprs
    )


@pytest.fixture
def linear_eqs_system() -> InstanceData:
    """
    Return an instance of TestGraphData corresponding to a
    system of linear equation and its unknown symbols.
    """
    m, n, o = sp.symbols("m n o")
    b, c, d = sp.symbols("b c d")
    x = sp.symbols("x")
    linear_eq_1 = m*x + b
    linear_eq_2 = n*x + c
    linear_eq_3 = o*x + d
    known_symbols = {
        m: np.array([sp.pi]),
        c: np.array([sp.Rational(1, 4)]),
        o: np.array([3 * sp.I]),
        x: np.array([-1])
    }
    exprs = {
        linear_eq_1,
        linear_eq_2,
        linear_eq_3
    }
    expr_to_dep = {
        linear_eq_1: set(),
        linear_eq_2: set(),
        linear_eq_3: set()
    }
    solvable_exprs = exprs
    graph_1 = GraphWrapper(linear_eq_1, known_symbols)
    graph_2 = GraphWrapper(linear_eq_2, known_symbols)
    graph_3 = GraphWrapper(linear_eq_3, known_symbols)
    graphs = {graph_1, graph_2, graph_3}
    dags = graphs
    exprs_adjacent_to_dags = set()
    solvable_symbols = {b, c, d, n}
    solvable_symbols_to_val = {
        d: np.array([3 * sp.I]),
        b: np.array([sp.pi]),
        n: np.array([sp.Rational(1, 4)])
    }
    test_expr = linear_eq_3
    test_dag = graph_3
    test_solved_symbols = {
        d: np.array([3 * sp.I])
    }
    test_solved_exprs = {linear_eq_3}
    return InstanceData(
        known_symbols,
        exprs,
        expr_to_dep,
        solvable_exprs,
        graphs,
        dags,
        exprs_adjacent_to_dags,
        solvable_symbols,
        solvable_symbols_to_val,
        test_expr,
        test_dag,
        test_solved_symbols,
        test_solved_exprs
    )


@pytest.fixture
def mixed_eqs_system() -> InstanceData:
    """
    Return an instance of TestGraphData corresponding to a
    system of mixed equation and its unknown symbols.
    """
    a, b, c, x = sp.symbols("a b c x")
    n, p = sp.symbols("n p")
    q = sp.symbols("q")
    eq_1 = a*x**2 + b*x + c
    eq_2 = n*x + p
    eq_3 = x - n*q/2
    known_symbols = {
        a: np.array([1]),
        b: np.array([0]),
        c: np.array([sp.Integer(-25)]),
        n: np.array([5])
    }
    exprs = {
        eq_1,
        eq_2,
        eq_3
    }
    expr_to_dep = {
        eq_1: {eq_2, eq_3},
        eq_2: {eq_1, eq_3},
        eq_3: {eq_1, eq_2}
    }
    solvable_exprs = exprs
    graph_1 = GraphWrapper(eq_1, known_symbols)
    graph_2 = GraphWrapper(eq_2, known_symbols)
    graph_3 = GraphWrapper(eq_3, known_symbols)
    graphs = {graph_1, graph_2, graph_3}
    dags = {graph_1}
    exprs_adjacent_to_dags = set()
    solvable_symbols = {x, p, q}
    solvable_symbols_to_val = {
        x: np.array([-5, 5]),
        q: np.array([-2, 2]),
        p: np.array([25, -25])
    }
    test_expr = eq_1
    test_dag = graph_1
    test_solved_symbols = {
        x: np.array([-5, 5])
    }
    test_solved_exprs = {eq_1}
    return InstanceData(
        known_symbols,
        exprs,
        expr_to_dep,
        solvable_exprs,
        graphs,
        dags,
        exprs_adjacent_to_dags,
        solvable_symbols,
        solvable_symbols_to_val,
        test_expr,
        test_dag,
        test_solved_symbols,
        test_solved_exprs
    )


@pytest.fixture
def incomplete_mixed_eqs_system() -> InstanceData:
    """
    Return an instance of TestGraphData corresponding to a
    system of an incomplete mixed equation and its unknown symbols.
    """
    a, b, c, x = sp.symbols("a b c x")
    n, p = sp.symbols("n p")
    q = sp.symbols("q")
    r, s, x = sp.symbols("r s x")
    eq_1 = a*x**2 + b*x + c
    eq_2 = n*x + p
    eq_3 = x - n*q/2
    eq_4 = r + s + x
    known_symbols = {
        a: np.array([1]),
        b: np.array([0]),
        c: np.array([sp.Integer(-25)]),
        n: np.array([5])
    }
    exprs = {
        eq_1,
        eq_2,
        eq_3,
        eq_4
    }
    expr_to_dep = {
        eq_1: {eq_2, eq_3, eq_4},
        eq_2: {eq_1, eq_3, eq_4},
        eq_3: {eq_1, eq_2, eq_4},
        eq_4: {eq_1, eq_2, eq_3}
    }
    solvable_exprs = {eq_1, eq_2, eq_3}
    graph_1 = GraphWrapper(eq_1, known_symbols)
    graph_2 = GraphWrapper(eq_2, known_symbols)
    graph_3 = GraphWrapper(eq_3, known_symbols)
    graph_4 = GraphWrapper(eq_4, known_symbols)
    graphs = {graph_1, graph_2, graph_3, graph_4}
    dags = {graph_1}
    exprs_adjacent_to_dags = set()
    solvable_symbols = {x, p, q}
    solvable_symbols_to_val = {
        x: np.array([-5, 5]),
        q: np.array([-2, 2]),
        p: np.array([25, -25])
    }
    test_expr = eq_1
    test_dag = graph_1
    test_solved_symbols = {
        x: np.array([-5, 5])
    }
    test_solved_exprs = {eq_1}
    return InstanceData(
        known_symbols,
        exprs,
        expr_to_dep,
        solvable_exprs,
        graphs,
        dags,
        exprs_adjacent_to_dags,
        solvable_symbols,
        solvable_symbols_to_val,
        test_expr,
        test_dag,
        test_solved_symbols,
        test_solved_exprs
    )


@pytest.fixture
def unsolvable_linear_eqs_system() -> InstanceData:
    """
    Return an instance of TestGraphData corresponding to a
    system of unsolvable linear equation and its unknown symbols.
    """
    m, n, o = sp.symbols("m n o")
    b, c, d = sp.symbols("b c d")
    x = sp.symbols("x")
    linear_eq_1 = m*x + b
    linear_eq_2 = n*x + c
    linear_eq_3 = o*x + d
    known_symbols = {
        m: np.array([sp.pi]),
        c: np.array([sp.Rational(1, 4)])
    }
    exprs = {
        linear_eq_1,
        linear_eq_2,
        linear_eq_3
    }
    expr_to_dep = {
        linear_eq_1: {linear_eq_2, linear_eq_3},
        linear_eq_2: {linear_eq_1, linear_eq_3},
        linear_eq_3: {linear_eq_1, linear_eq_2}
    }
    solvable_exprs = set()
    graph_1 = GraphWrapper(linear_eq_1, known_symbols)
    graph_2 = GraphWrapper(linear_eq_2, known_symbols)
    graph_3 = GraphWrapper(linear_eq_3, known_symbols)
    graphs = {graph_1, graph_2, graph_3}
    dags = set()
    exprs_adjacent_to_dags = set()
    solvable_symbols = set()
    solvable_symbols_to_val = {}
    test_expr = None
    test_dag = None
    test_solved_symbols = {}
    test_solved_exprs = set()
    return InstanceData(
        known_symbols,
        exprs,
        expr_to_dep,
        solvable_exprs,
        graphs,
        dags,
        exprs_adjacent_to_dags,
        solvable_symbols,
        solvable_symbols_to_val,
        test_expr,
        test_dag,
        test_solved_symbols,
        test_solved_exprs
    )


@pytest.fixture
def complex_constant_eq() -> InstanceData:
    x = sp.symbols("x")
    expr = sp.sqrt(sp.pi * x / 4 * sp.I)

    known_symbols = {}
    exprs = {expr}
    expr_to_dep = {expr: set()}
    solvable_exprs = {expr}

    graph = GraphWrapper(expr, known_symbols)
    graphs = {graph}
    dags = graphs

    exprs_adjacent_to_dags = set()
    solvable_symbols = {x}
    solvable_symbols_to_val = {
        x: np.array([sp.Integer(0)])
    }

    test_expr = expr
    test_dag = graph
    test_solved_symbols = {
        x: np.array([sp.Integer(0)])
    }
    test_solved_exprs = {expr}

    return InstanceData(
        known_symbols,
        exprs,  # type: ignore
        expr_to_dep,  # type: ignore
        solvable_exprs,
        graphs,
        dags,
        exprs_adjacent_to_dags,
        solvable_symbols,
        solvable_symbols_to_val,
        test_expr,
        test_dag,
        test_solved_symbols,
        test_solved_exprs,  # type: ignore
    )


@pytest.fixture(
    params=(
        "individual_linear_eq",
        "linear_eqs_system",
        "mixed_eqs_system",
        "incomplete_mixed_eqs_system",
        "unsolvable_linear_eqs_system",
        "complex_constant_eq"
        )
    )
def data(request) -> InstanceData:
    return request.getfixturevalue(request.param)


class TestGraphInstance:
    @pytest.fixture(autouse=True)
    def initialize_instance(self, data: InstanceData) -> None:
        self.instance = InstancerGraph(
            data.known_symbols_map,
            data.exprs
        )

    def test_graph_wrapper_prop(self) -> None:
        for graph in self.instance.graph_wrappers:
            assert isinstance(graph, GraphWrapper)

    def test_expr_to_graph_prop(self, data: InstanceData) -> None:
        for expr, graph in self.instance.expr_to_graph.items():
            assert expr in data.exprs
            assert isinstance(graph, GraphWrapper)

    def test_graph_exprs_to_dependencies_prop(
        self,
        data: InstanceData
            ) -> None:
        assert (
            data.exprs_to_dependency
            == self.instance.graph_expr_to_dependency
        )

    def test_extract_all_dags(self, data: InstanceData) -> None:
        for dag in self.instance.all_dags:
            assert isinstance(dag, GraphWrapper)
            assert dag.is_dag is True
            assert dag.expr in data.solvable_exprs

    def test_extract_dags(self, data: InstanceData) -> None:
        extracted_dags = self.instance._extract_dags(data.graphs)
        for e in extracted_dags:
            print(e.expr)
        assert data.dags == extracted_dags

    def test_get_adjacent_to_dags(self, data: InstanceData) -> None:
        self.instance.solve_solvable_symbols()
        exprs_adjacent_to_dags = {
            graph.expr
            for graph in self.instance._get_adjacent_to_dags()
        }
        assert data.exprs_adjacent_to_dags == exprs_adjacent_to_dags

    def test_update_instance(self, data: InstanceData) -> None:
        if data.test_dag:
            self.instance._update_instance(data.test_dag)
            data.known_symbols_map.update(data.test_solved_symbols)
        assert data.test_solved_exprs == self.instance.solved_exprs
        assert data.known_symbols_map == self.instance.known_symbols_map

    def test_solve_solvable_symbols(self, data: InstanceData) -> None:
        expected_symbols = data.known_symbols_map.copy()
        expected_symbols.update(data.solvable_symbols_to_value)
        self.instance.solve_solvable_symbols()
        assert data.solvable_exprs == self.instance.solved_exprs
        for expected_symbol, expected_value in expected_symbols.items():
            known_value = data.known_symbols_map[expected_symbol]
            assert np.array_equiv(expected_value, known_value)
