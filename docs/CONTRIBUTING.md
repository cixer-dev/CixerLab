# Contribution Guidelines

Contributions to this repository should improve existing features while preserving the project’s goals, coding style, stability, and performance.

Before submitting a contribution, discuss the proposed changes by opening an issue or contacting the project maintainer by email.

# Python Code Style Guidelines

To maintain consistency across the project, ensure that all Python code follows the guidelines below. If you need to deviate from any of them, provide a clear justification.

1. Write all code in English.
2. Follow the `PEP 8` style guidelines. Using `Flake8` is recommended.
3. Add docstrings following the `Sphinx` documentation style.
4. Use as few comments as possible. When comments are necessary, keep them brief, concise, and clear.
5. Use specific type hints in function and method signatures.
6. Do not use Hungarian notation, magic numbers, or prefixes and suffixes that indicate a variable’s or attribute’s data type. Use type annotations instead.
7. Design functions and methods to accept no more than two arguments whenever possible.

# Pull Request Guidelines

1. Ensure that every repository change includes an appropriate version increment in [`pyproject.toml`](pyproject.toml) according to the `SemVer` versioning scheme. Do not change the version when a modification affects only the CI configuration or does not affect the application’s front-end or back-end.

2. Ensure that all modifications, including assets and source code, use terminology and content compatible with the project’s `MIT` license.

3. Ensure that all dependencies introduced by your contribution are explicitly listed in [`pyproject.toml`](pyproject.toml), located at the project root, and are compatible with `Poetry`.

4. Update the [`README.md`](README.md) file as necessary and verify that the installation instructions work correctly.

5. Merge a pull request only after it has been reviewed and approved by the lead developer.