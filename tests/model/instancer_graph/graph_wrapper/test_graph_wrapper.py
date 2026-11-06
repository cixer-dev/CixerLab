import pytest
import sympy as sp
import numpy as np

from tests.model.instancer_graph.graph_wrapper.graph_data import \
    GraphData
from src.cixerlab.model.instancer_graph.graph_wrapper.main import GraphWrapper
from src.cixerlab.model.instancer_graph.graph_wrapper.expr_logic.solution \
    import Solution
from src.cixerlab.model.instancer_graph.graph_wrapper.expr_logic.expr_analyzer \
    import ExpressionAnalyzer


@pytest.fixture()
def first_pythagorean_triple():
    c = sp.symbols("c", positive=True)

    expr = c**2 - 25
    solution = sp.Integer(5)

    return GraphData(
        expr=expr,
        known_symbols_map={},
        is_dag=True,
        unknown_symbols={c},
        formatted_symbol_to_dependency={"c": []},
        symbol_to_values={c: np.array([5])},
        update_test_known_symbols={c: np.array([5])},
        test_solution_to_subs=(solution, np.array([5]).flat),
    )


@pytest.fixture()
def zero_fraction_product():
    p, q, r, y = sp.symbols("p q r y")

    expr = y - sp.Rational(0, 7) * p - q * r
    solution = q * r
    solution_values = np.array([6])

    return GraphData(
        expr=expr,
        known_symbols_map={
            p: np.array([5]),
            q: np.array([2]),
            r: np.array([3]),
        },
        is_dag=True,
        unknown_symbols={y},
        formatted_symbol_to_dependency={"y": []},
        symbol_to_values={y: solution_values},
        update_test_known_symbols={y: solution_values},
        test_solution_to_subs=(solution, solution_values.flat),
    )


@pytest.fixture()
def trigonometric_irrational():
    theta, y = sp.symbols("theta y")

    expr = y - sp.sqrt(2) * sp.sin(theta) - sp.cos(theta)  # type: ignore
    solution = sp.sqrt(2) * sp.sin(theta) + sp.cos(theta)  # type: ignore
    solution_values = np.array([1 + sp.sqrt(2) / 2])  # type: ignore

    return GraphData(
        expr=expr,
        known_symbols_map={theta: np.array([sp.pi / 4])},
        is_dag=True,
        unknown_symbols={y},
        formatted_symbol_to_dependency={"y": []},
        symbol_to_values={y: solution_values},
        update_test_known_symbols={y: solution_values},
        test_solution_to_subs=(solution, solution_values.flat),
    )


@pytest.fixture(
    params=(
        "first_pythagorean_triple",
        "zero_fraction_product",
        "trigonometric_irrational",
    ))
def data(request) -> GraphData:
    return request.getfixturevalue(request.param)


class TestGraphWrapper:
    """Test the behavior of the GraphWrapper class."""

    @pytest.fixture(autouse=True)
    def init_graph(self, data: GraphData):
        """Initialize a GraphWrapper instance for each test."""
        self.graph = GraphWrapper(data.expr, data.known_symbols_map)

    def test_is_dag_prop(self, data: GraphData):
        """Check that the graph's DAG property matches the test data."""
        assert data.is_dag == self.graph.is_dag

    def test_unknown_symbols_prop(self, data: GraphData):
        """Check that the graph's unknown symbols match the test data."""
        assert data.unknown_symbols == self.graph.unknown_symbols

    def test_solution_prop(self):
        """Check that the graph solution is a Solution instance."""
        assert isinstance(self.graph.solution, Solution)

    def test_formatted_symbol_to_dependency_prop(self, data: GraphData):
        """Check the graph's formatted symbol dependencies."""
        assert data.formatted_symbol_to_dependency \
            == self.graph.formatted_symbol_to_dependency

    def test_expr_analyzer(self):
        """Check that the graph has an ExpressionAnalyzer instance."""
        assert isinstance(self.graph.expr_analyzer, ExpressionAnalyzer)

    def test_update_known_symbols(self, data: GraphData):
        """Check that the graph updates its known symbols correctly."""
        self.graph.update_known_symbols(data.update_test_known_symbols)
        assert data.update_test_known_symbols == self.graph.known_symbols_map

    def test_get_symbol_to_substitution_prop(self, data: GraphData):
        """Check substitutions returned by the graph's getter."""
        if data.symbol_to_values:
            for symbol, values in data.symbol_to_values.items():
                graph_symbol_to_subs = self.graph.get_symbol_to_substitution()
                assert np.array_equiv(graph_symbol_to_subs[symbol], values)

    def test_symbol_to_substitution_prop(self, data: GraphData):
        """Check the graph's symbol-to-values substitutions."""
        if data.symbol_to_values:
            for symbol, values in data.symbol_to_values.items():
                graph_symbol_to_subs = self.graph.symbol_to_values
                assert np.array_equiv(graph_symbol_to_subs[symbol], values)

    def test_calc_substitutions(self, data: GraphData):
        """Check that the graph calculates the expected substitutions."""
        test_solution = data.test_solution_to_subs[0]
        subs = data.test_solution_to_subs[1]
        assert \
            self.graph._calc_substitutions(test_solution) == subs
