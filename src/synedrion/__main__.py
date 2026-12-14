"""
Entry point for the `synedrion` package, invoked as a module.

Usage
-----
To launch the command-line interface, execute::

    python -m synedrion


See Also
--------
synedrion.cli: Module implementing the application's command-line interface.
"""

from .cli import app

app()
