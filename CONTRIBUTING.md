# Contributing

## Setup

```bash
git clone https://github.com/tsumikillm/TsumikiLLM.git
cd TsumikiLLM
pip install -e ".[dev]"
```

## Tests

```bash
pytest tests/ -v
```

98+ tests must pass before any PR.

## Code Rules

- Python 3.10+ with full type hints
- Dataclasses only in core (Pydantic only in server.py)
- Analyzer scores must return `float` in `[0.0, 100.0]`
- `_STACK_PATTERNS` lambdas: `StackProfile → bool`

## Pull Requests

Branch naming: `feature/`, `fix/`, `chore/`  
Conventional Commits required. One concern per PR.
