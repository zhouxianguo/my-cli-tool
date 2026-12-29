# my-cli-tool

A Python command-line tool.

## Requirements

- Python >= 3.9

## Install

Clone the repository and install in editable mode:

```bash
git clone https://github.com/zhouxianguo/my-cli-tool.git
cd my-cli-tool
python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux/macOS
# source .venv/bin/activate
pip install -e .
```

## Usage

```bash
my-cli-tool --help
my-cli-tool hello
```

## Run tests

```bash
pip install pytest
pytest
```

## Project structure

```
src/my_cli_tool/
├── __init__.py
└── cli.py        # CLI entry point
tests/
└── test_cli.py
pyproject.toml
```

## License

[MIT](LICENSE)
