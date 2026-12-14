# Architecture

The installed `synedrion` command and `python -m synedrion` both invoke the Typer application in `synedrion.cli`. The application delegates diagnostic formatting to the package's `info()` function.
