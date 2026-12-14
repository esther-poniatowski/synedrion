# Contributing to Synedrion

The [installation guide](docs/guide/installation.md) sets up a local checkout for development.

Run the scaffold's command-line tests from the repository root.

```sh
python -m pytest tests/test_synedrion/test_cli.py
```

[Command-line conventions](docs/internals/cli-conventions.md) define shared option names and exit statuses. Development tool settings live in `config/tools/`.

To use the repository's commit message template, run `git config commit.template .gitmessage` from the repository root.
