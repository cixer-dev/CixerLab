CixerLab is a mathematical computer algebra system (CAS) library that provides tools for inferring unknown variables and determining their values in a system of expressions. Given a system of expressions and the values of known symbols within that system, the library determines the possible values of the unknown symbols. To determine the order in which the system can be solved, CixerLab represents expressions as directed acyclic graphs (DAGs) and uses graph-theoretic algorithms to solve them sequentially, incorporating inferred values until the system is fully resolved.

# Why This Project Is Useful

CixerLab can be used for a range of mathematical and experimental applications. For example, when studying the motion of an object, you can provide a system of equations based on Newtonian mechanics together with known values, such as the initial and final positions, mass, and travel time. The library can then determine unknown quantities, such as acceleration, instantaneous velocity, and the force acting on the object.

You can also use mathematical constructs supported by the SymPy library, including limits, derivatives, integrals, trigonometric functions, and matrices. Because calculations are performed symbolically, this approach can avoid floating-point rounding errors and other numerical inaccuracies that may arise in numerical computation.

Researchers, software developers, and technology enthusiasts may also use this project as a reference implementation for software that uses a similar technical stack. See [`docs/tech_stack.md`](docs/tech_stack.md) for more information.

# How to Get This Project

## Building from Source

To build the project from source, follow these steps:

1. Create a directory for the project and open it in your terminal.

2. Clone this repository into the directory:

```bash
git clone https://github.com/cixer-dev/CixerLab.git
```

3. If you have not already done so, install the Poetry dependency manager. See the official Poetry documentation for platform-specific recommendations: [https://python-poetry.org/docs/](https://python-poetry.org/docs/).

4. Install the project dependencies in a virtual environment by running:

```bash
poetry install
```

Alternatively, you can install the dependencies manually using `pip` or another dependency-management tool and the [`requirements.txt`](requirements.txt) file:

```bash
pip install -r requirements.txt --no-deps
```

> **Warning:** When installing an exported `requirements.txt` file with `pip`, use the `--no-deps` flag. Poetry has already resolved the dependencies, and the exported file includes the direct and transitive requirements. Allowing `pip` to resolve them again is unnecessary and may cause conflicts.

> **Note:** For development, installing the project with Poetry is strongly recommended to help avoid compatibility issues.

# Project Documentation

The project documentation is currently under development and is not yet publicly available.

# How to Contribute

For guidance on the project's contribution standards and practices, see [`docs/CONTRIBUTING.md`](docs/CONTRIBUTING.md).

# Bibliography

> Csárdi, G., & Nepusz, T. (2006). The igraph software package for complex network research. *InterJournal, Complex Systems*, 1695. https://igraph.org

> Harris, C. R., Millman, K. J., van der Walt, S. J., Gommers, R., Virtanen, P., Cournapeau, D., Wieser, E., Taylor, J., Berg, S., Smith, N. J., Kern, R., Picus, M., Hoyer, S., van Kerkwijk, M. H., Brett, M., Haldane, A., Fernández del Río, J., Wiebe, M., Peterson, P., Gérard-Marchant, P., Sheppard, K., Reddy, T., Weckesser, W., Abbasi, H., Gohlke, C., & Oliphant, T. E. (2020). Array programming with NumPy. *Nature, 585*, 357–362. https://doi.org/10.1038/s41586-020-2649-2

> Meurer, A., Smith, C. P., Paprocki, M., Čertík, O., Kirpichev, S. B., Rocklin, M., Kumar, AMiT, Ivanov, S., Moore, J. K., Singh, S., Rathnayake, T., Vig, S., Granger, B. E., Muller, R. P., Bonazzi, F., Gupta, H., Vats, S., Johansson, F., Pedregosa, F., Curry, M. J., Terrel, A. R., Roučka, Š., Saboo, A., Fernando, I., Kulal, S., Cimrman, R., & Scopatz, A. (2017). SymPy: Symbolic computing in Python. *PeerJ Computer Science, 3*, e103. https://doi.org/10.7717/peerj-cs.103

> Wilson, R. J. (2010). *Introduction to graph theory* (5th ed.). Pearson.
