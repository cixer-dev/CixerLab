CixerLab is a mathematical computer algebra system (CAS) library that provides tools for inferring unknown variables and determining their values in a system of expressions. Given a system of expressions and the values of known symbols within that system, the library determines the possible values of the unknown symbols. To determine the order in which the system can be solved, CixerLab represents expressions as directed acyclic graphs (DAGs) and uses graph-theoretic algorithms to solve them sequentially, incorporating inferred values until the system is fully resolved. Moreover, the project provides the user with tools for the graph representation of algebraic expressions, algebraic expression analyzers, and algebraic solvers.

# Why This Project Is Useful

CixerLab can be used for a range of mathematical and experimental applications. For example, when studying the motion of an object, you can provide a system of equations based on Newtonian mechanics together with known values, such as the initial and final positions, mass, and travel time; the library can then determine unknown quantities, such as acceleration, instantaneous velocity, and the force acting on the object.

You can also use pure mathematical constructs supported by the SymPy library, including limits, derivatives, integrals, trigonometric functions, and matrices. Because calculations are performed symbolically, this approach can avoid floating-point rounding errors and other numerical inaccuracies that may arise in numerical computation.

# How Can I Get Started with the Project?

First, it is necessary to understand the mathematical foundations of the software implementation. The [Mathematical Logic section](mathematical_logic.md) provides a general explanation of the main algorithms used by the program.

It is recommended that you be familiar with concepts related to graph theory and CAS systems. This knowledge is essential to understanding the internal logic. You can find useful links and references in the bibliography of the Mathematical Logic section.

Similarly, the technical aspects are also essential. That is why the project’s technical details are compiled in the [Tech Stack section](tech_stack.md), which lists the technologies used. You can find specific guides for these technologies online and in their respective documentation. The [API Reference section](api.md) can also help if you want to explore the documentation for each module and the program’s structure.

If you want to contribute, you can do so by following the contribution guidelines in the [GitHub repository](https://github.com/cixer-dev/CixerLab).
