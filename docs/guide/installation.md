# Installation

From a local checkout, create and activate the Synedrion development environment, then install the package in editable mode.

```sh
conda env create -f environment.yml
conda activate synedrion
python -m pip install -e .
synedrion info
```

The `info` command prints the package version and the platform it is running on.
