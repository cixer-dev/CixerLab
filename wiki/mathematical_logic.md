# Mathematical Logic

This section explains the main elements of the code from a mathematical perspective. It is organized around questions about how the code works. The questions are not arranged in a strict sequence, but reading them in order is recommended.

The section first describes how an `InstancerGraph` object is solved, then explains the most important steps.

![D.1: The process for solving an InstancerGraph](assets/solve_instancer_graph_flow.svg)

**D.1: The process for solving an `InstancerGraph`**

## What Is an Expression?

The `expressions` parameter is a set of `SymPy.Expr` objects. Each `SymPy.Expr` represents an algebraic expression involving symbols and mathematical operations. In this library, each expression represents an equation whose right-hand side is zero. For example, the equations $E = mc^2$, $\sin(x) = \tan(x)\cos(x)$, and $ax^2 + bx + c = 0$ can be represented by the expressions $E - mc^2$, $\sin(x) - \tan(x)\cos(x)$, and $ax^2 + bx + c$, respectively. The library uses this zero-residual form because of limitations in how it determines dependencies.

For example:

```python
E, m, a, b, c, x = sp.symbols("E m a b c x")

expressions = {
    E - m * c**2,
    sp.sin(x) - sp.tan(x) * sp.cos(x),
    a * x**2 + b * x + c,
}
```

> **Warning:** When using the model implementations directly, each symbol must be declared as a SymPy symbol. The wrappers provide more flexibility when accepting this parameter. In the following library examples, symbols are not declared manually for the sake of practicality.

## What Is a Known Symbols Map?

The `known_symbols_map` maps symbols to vectors of possible values. Each vector is represented internally as a one-dimensional NumPy array.

The value associated with each key in `known_symbols_map` is an array because the algorithm can handle symbols with multiple candidate values. Each value is considered during substitution of the discovered symbols. The solver also takes into account the assumptions declared on the original symbol when it was defined. For example, if a symbol is declared with the property `"positive=True"`, its solution will not be negative.

The elements must be compatible with the substitutions performed using SymPy’s `subs` method, which is available on each `SymPy.Expr` object. They may be Python primitive values such as `int`, `float`, or `complex`, NumPy values, or SymPy values.

For example:

```python
known_symbols_map = {
    a: np.array([sp.pi]),
    b: np.array([sp.Rational(1, 4)]),
    c: np.array([3 * sp.I]),
    d: np.array([-1], dtype=np.int64),
}
```

The map is permitted to contain symbolic expressions involving other symbols. For example:

```python
known_symbols_map = {
    y: x**2,
    S: n * (n + 1) / 2,
    c: a**2 + b**2,
}
```

However, the library’s tests and solving logic do not treat symbolic relationships in the map as the intended way to represent dependencies. Instead, those relationships should be expressed as equations:

```python
expressions = {
    y - x**2,
    S - n * (n + 1) / 2,
    c - a**2 - b**2,
}
```

## What Is a Graph of an Expression?

Programmatically, a graph of an expression is a `GraphWrapper` object. This object takes two arguments: an expression and a `known_symbols_map`. From these arguments, it creates an `ExpressionAnalyzer` object, which generates a dependency map.

Several processes occur inside `GraphWrapper` to produce this dependency map. First, the algorithm determines all the symbols in the expression. Then it solves the expression for each symbol to find its possible solutions in terms of the other symbols in the expression. If a symbol has more than one solution, all solutions are included, even if they contain complex-number terms. Once the algorithm has determined the possible solutions for the symbols, it counts the number of unknown symbols in each solution and selects the solution with the fewest unknown symbols. Finally, it creates the dependency map. In this map, each symbol in the original expression is represented as a key whose value is the set of unknown symbols in the selected solution with the fewest unknowns.

Using this map, the `GraphWrapper` object can act as a directed graph constructed from the dependency map. Each vertex represents a symbol, and directed edges represent dependency relationships between symbols. An edge from vertex $X$ to vertex $Y$ means that $Y$ is in the set of dependent symbols for $X$ in the dependency map. In other words, if $Y$ is pointed to by $X$, then $Y$ is needed to obtain the selected solutions for $X$.

For example, consider this `GraphWrapper` instance:

```python
expr = F - a * m

known_symbols_map = {
    F: np.array([10]),
}

graph = GraphWrapper(expr, known_symbols_map)
```

The internal representation of `graph` may look like this:

![D.2: Graph representation of the expression involving F, m, and a](assets/graph_f_m_a.svg)

**D.2: Graph representation of the expression involving $F$, $m$, and $a$**

Here, vertex $F$ has no outgoing edges. This is because $F$ is a known value, so the algorithm does not solve for it. Therefore, $F$ has no dependencies. Moreover, $F$ cannot be a dependency of another symbol vertex because, in this representation, dependencies contain only unknown symbols.

The symbol $a$ depends on $m$ because the algebraic solution for $a$ in this expression is:

$$
a = \frac{F}{m}
$$

The symbols in this solution are $F$ and $m$. However, $F$ is a known symbol, so only $m$ is selected as a dependency.

Similarly, the algebraic solution for $m$ in this expression is:

$$
m = \frac{F}{a}
$$

Again, $F$ is a known symbol, so $a$ is the only symbol in the solution that is treated as a dependency.

The dependency map therefore looks like this internally:

```python
dependency_map = {
    F: set(),
    a: {m},
    m: {a},
}
```

This is why $a$ depends on $m$ and $m$ depends on $a$.

> **Note:** `GraphWrapper` contains methods that handle dependencies in different ways. This section describes only the formatted graph representation. Keep this in mind if you implement this class in your own system.

Another way to represent relationships between symbols is to include directed edges from $X$ to $Y$ even when $Y$ is a known symbol. This approach is more natural from an algebraic perspective and forms the basis of the unformatted graph representation shown below.

The following is an example of the same graph in the unformatted representation:

![D.3: Unformatted graph representation of the expression involving F, m, and a](assets/unformatted_graph_f_m_a.svg)

**D.3: Unformatted graph representation of the expression involving $F$, $m$, and $a$**

Another example uses the following expression and known values:

```python
expr = F_1 + F_2 + F_3 + F_r

known_symbols_map = {
    F_1: np.array([-10]),
    F_2: np.array([20]),
    F_3: np.array([1]),
}

graph = GraphWrapper(expr, known_symbols_map)
```

The unformatted graph may look like this:

![D.4: Unformatted graph representation of the expression involving forces](assets/unformatted_forces_graph.svg)

**D.4: Unformatted graph representation of the expression involving forces**

## Why Is It Important for an Expression Graph to Be a DAG?

A directed acyclic graph (DAG) is a directed graph that contains no directed cycles. In a directed cycle, following the edges from a vertex eventually leads back to that same vertex. A DAG has at least one topological ordering.

In CixerLab, the `GraphWrapper.is_dag` property returns `True` if the formatted dependency graph is acyclic and `False` if it contains cycles. The check is performed on an `igraph` graph built from the dependency map, using an implementation of Kahn’s algorithm. When the dependency graph is acyclic, `GraphWrapper` can use the solution expressions and substitute known values to evaluate the unknown symbols.

> **Note:** The returned values are stored in NumPy arrays as exact symbolic objects, which preserves their precision. For example, if the algorithm solves for a symbol whose mathematical value is $\frac{\pi^2}{6}$, it represents the value as `SymPy.pi**2/6` rather than as an approximated floating-point value such as `1.644934067`.

This method does not, by itself, prove that an arbitrary mathematical equation has an algebraic solution that can be substituted with known symbols to obtain a numerical solution. However, it is often an effective method for solving systems that can be solved sequentially rather than simultaneously. The method is covered by numerous test cases in the project's test directory, including solutions involving complex numbers, polynomial expressions, fractional expressions, and systems involving trigonometric functions, exponential functions, logarithmic functions, derivatives, and integration with multiple variables.

Consider the following example:

![D.5: Dependency graph for the Newtonian position equation](assets/graph_newtonian_position.svg)

**D.5: Dependency graph for the Newtonian position equation**

The graph represents the following expression and known values:

```python
expr = X - (X_0 + v * t + a * t**2 / 2)

known_symbols_map = {
    X: np.array([100]),
    v: np.array([10]),
    t: np.array([2]),
    a: np.array([3]),
}

graph = GraphWrapper(expr, known_symbols_map)
```

Here, $X_0$ is the only unknown symbol. Rearranging the expression gives:

$$
X_0 = X - vt - \frac{at^2}{2}
$$

Substituting the known values gives $X_0 = 74$.

Using the representation method described earlier, the algorithm can determine that the dependency map of the graph is:

```python
dependency_map = {
    X_0: set(),
    X: set(),
    v: set(),
    t: set(),
    a: set(),
}
```

It can then determine that the graph is a DAG and that all the other symbols have known values.

## What Is an Adjacent Graph?

Two graphs, $G_1$ and $G_2$, are adjacent in this context if they share at least one unknown symbol. `InstancerGraph` uses these shared unknown symbols to identify which expressions may be affected when new values are inferred.

Consider the following diagram:

![D.6: Example of adjacent graphs in an InstancerGraph](assets/instancer_graph_example.svg)

**D.6: Example of adjacent graphs in an `InstancerGraph`**

Here, $G_2$ is adjacent to $G_1$ because they share the unknown symbol $m$. Likewise, $G_2$ is adjacent to $G_3$ because they share the unknown symbol $a$. `InstancerGraph` is an undirected, simple graph, unlike the directed graphs used by `GraphWrapper`.

When `InstancerGraph.solve_solvable_symbols` finds and solves the initial DAGs, it updates the `known_symbols_map` with the inferred values. It then checks the graphs adjacent to the currently solvable DAGs to determine whether any have become DAGs after the update. This process repeats until no more adjacent graphs can be solved.

Restricting these subsequent checks to adjacent graphs is an implementation optimization. Checking only adjacent graphs, rather than every graph corresponding to an equation in the system, significantly reduces the number of checks required for large graphs. Under the library’s dependency model, a graph that shares no unknown symbols with the solved DAGs cannot be affected by the values inferred from them.

## Bibliography

Csárdi, G., & Nepusz, T. (2006). The igraph software package for complex network research. *InterJournal, Complex Systems*, 1695. https://igraph.org

Harris, C. R., Millman, K. J., van der Walt, S. J., Gommers, R., Virtanen, P., Cournapeau, D., Wieser, E., Taylor, J., Berg, S., Smith, N. J., Kern, R., Picus, M., Hoyer, S., van Kerkwijk, M. H., Brett, M., Haldane, A., Fernández del Río, J., Wiebe, M., Peterson, P., . . . Oliphant, T. E. (2020). Array programming with NumPy. *Nature, 585*, 357–362. https://doi.org/10.1038/s41586-020-2649-2

Kahn, A. B. (1962). Topological sorting of large networks. *Communications of the ACM, 5*(11), 558–562. https://doi.org/10.1145/368996.369025

Meurer, A., Smith, C. P., Paprocki, M., Čertík, O., Kirpichev, S. B., Rocklin, M., Kumar, A., Ivanov, S., Moore, J. K., Singh, R., Rathnayake, T., Vig, S., Granger, B. E., Muller, R. P., Bonazzi, F., Gupta, H., Vats, S., Johansson, F., Pedregosa, F., . . . Scopatz, A. (2017). SymPy: Symbolic computing in Python. *PeerJ Computer Science, 3*, Article e103. https://doi.org/10.7717/peerj-cs.103

Wilson, R. J. (2010). *Introduction to graph theory* (5th ed.). Pearson.