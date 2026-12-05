# Installation

This section explains the most common ways to install the CixerLab package in a Python environment. The most recommended option for a usual installation of CixerLab as a dependency is unpacking it from PyPI. Alternative installation methods are included in case the primary methods fail.

> **Note:** For internal development, installing the project from GitHub is recommended with Poetry to help avoid dependency compatibility issues.

## Installation with Poetry

### Installation from PyPI

1. Ensure that Python is installed on your machine.
2. Install Poetry if you do not already have it. See the [official Poetry installation guide](https://python-poetry.org/docs/#installation).
3. Create a new Poetry project or open an existing one. For guidance, see [Poetry’s basic usage documentation](https://python-poetry.org/docs/basic-usage/).
4. From the project directory, run:

```bash
poetry add cixerlab
```

### Installation from Git with Poetry

1. Create a directory for the project and open it in your terminal.
2. Clone this repository into the directory:

```bash
git clone https://github.com/cixer-dev/CixerLab.git
```

3. Change to the repository directory.
4. Install Poetry if you do not already have it. See the [official Poetry installation guide](https://python-poetry.org/docs/#installation).
5. Install the project and its dependencies in a Poetry-managed virtual environment:

```bash
poetry install
```

### Installation from a GitHub release with Poetry

1. Download the latest project wheel from the [CixerLab releases page](https://github.com/cixer-dev/CixerLab/releases).
2. Create or open a Poetry project and install Poetry if you have not already done so. See the [official Poetry installation guide](https://python-poetry.org/docs/#installation).
3. From the Poetry project directory, run the following command, replacing the path with the location of the downloaded wheel:

```bash
poetry add /path/to/downloaded-wheel.whl
```

## Other Python environment managers

### Installation from PyPI with another Python environment manager

1. Check your chosen Python environment manager’s documentation to confirm that it supports installing packages from PyPI. Examples include `venv` or `virtualenv` with pip, `Pipenv`, `uv`, and `Conda` environments using pip for packages from PyPI.
2. Activate the target environment, if needed. If it supports pip, run:

```bash
python -m pip install cixerlab
```

If your environment manager uses a specific command for installing packages, consult its documentation and use that command to install the package named `cixerlab`.

### General installation from Git

1. Create a directory for the project and open it in your terminal.
2. Clone this repository into the directory:

```bash
git clone https://github.com/cixer-dev/CixerLab.git
```

3. Change to the repository directory.
4. Create and activate a Python environment using your preferred Python environment manager, if you have not already done so.
5. Install the project dependencies from `requirements.txt`, then install CixerLab from the repository:

```bash
python -m pip install -r requirements.txt --no-deps
```

> **Warning:** Use the `--no-deps` flag when installing from `requirements.txt` if that file contains the complete dependency set. This prevents pip from resolving those dependencies again, which is unnecessary and may cause conflicts.
