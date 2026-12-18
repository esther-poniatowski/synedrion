<a id="top-level"></a>

# Top-level

Package entry point and modules outside any subpackage.

<a id="synedrion"></a>

## synedrion

<a id="synedrion.info"></a>

### synedrion.info()

Format diagnostic information on package and platform.

<a id="module-synedrion.cli"></a>

<a id="command-line"></a>

## Command Line

Command-line interface for the synedrion package.

Defines commands available via python -m synedrion or synedrion if installed as a script.

<a id="commands"></a>

### Commands

info : Display diagnostic information.

> **See also**
>
> `typer.Typer`
> : Library for building CLI applications: [https://typer.tiangolo.com/](https://typer.tiangolo.com/)

<a id="synedrion.cli.cli_info"></a>

### synedrion.cli.cli_info()

Display version and platform diagnostics.

<a id="synedrion.cli.main_callback"></a>

### synedrion.cli.main_callback(\_version=<typer.models.OptionInfo object>)

Root command for the package command-line interface.
