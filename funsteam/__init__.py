"""Package shim for local development.

When running this repository from the project root (without installing the
package), Python won't find the real package files under `src/`. This small
shim inserts the `src/funsteam` directory at the front of the package
`__path__` so `import funsteam.*` resolves to the source files.

This is a light, non-invasive development convenience. For a proper long-term
solution, install the package in editable mode (`pip install -e .`) or add a
`pyproject.toml`/`setup.cfg`.
"""
from pathlib import Path

# Locate the project's `src/funsteam` directory relative to this file.
shim = Path(__file__).resolve().parent.parent / "src" / "funsteam"
if shim.exists():
    # Prepend so the real package code is found first.
    __path__.insert(0, str(shim))
