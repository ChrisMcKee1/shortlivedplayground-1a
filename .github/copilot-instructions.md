---
name: Agent Framework DevUI Quickstart
description: Architecture, patterns, and implementation guidelines for the Agent Framework application with DevUI support and CLI entrypoint.
applyTo: "**"
---

# Agent Framework DevUI Quickstart - AI Coding Instructions

## Project Overview

This is an **Agent Framework application** that provides a runnable agent with both a **DevUI** (interactive testing interface) and a **CLI** entrypoint. The architecture is intentionally modular to separate core agent logic from execution contexts.

## Architecture & Key Components

### Three-Layer Structure
1. **Agent Definition** (`agents/quickstart_agent/agent.py`): A minimal agent module that imports and instantiates a configured agent—this is what DevUI discovers and runs.
2. **Shared Agent Factory** (`app/agent.py`): Core logic to build a ChatAgent with model client selection (Azure OpenAI or OpenAI). Houses `build_agent()` and `run_once()` for reuse across CLI and DevUI.
3. **Configuration** (`app/config.py`): Environment-driven config loaded via `dotenv`. Uses dual naming conventions for Azure/OpenAI fields (e.g., `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` or `AZURE_OPENAI_DEPLOYMENT_NAME`).

### Data Flow
```
.env or environment variables 
    → AppConfig.from_env() 
    → build_agent(config) 
    → ChatAgent instance → DevUI or CLI
```

## Running & Testing

### CLI Execution
```bash
python -m app.cli  # Runs async entrypoint using default_prompt from .env
```
Uses `asyncio.run(main())` in `app/cli.py` → `run_once()` → agent response to stdout.

### DevUI Server
```bash
python -m app.devui_server  # In-process registration (port 8080 default)
# or
devui ./agents --port 8080   # CLI discovery mode
```
Set `PYTHONPATH` to project root if agents import sibling modules. DevUI auto-opens unless `DEVUI_AUTO_OPEN=false`.

### Testing
```bash
python -m unittest discover -s tests  # Discovers and runs all test_*.py files
```
Tests use environment variable setup/teardown in `setUp()`/`tearDown()` to isolate config validation. See `tests/test_config.py` for the pattern.

## Configuration & Environment Variables

**Configuration follows a "one provider at a time" model:**
- **Azure OpenAI path**: `AZURE_OPENAI_ENDPOINT` + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` + `AZURE_OPENAI_API_KEY`
- **OpenAI path**: `OPENAI_API_KEY` + `OPENAI_CHAT_MODEL_ID`

Both provider blocks can exist in `.env`; validation in `AppConfig.validate()` checks that one complete set is present, raising `RuntimeError` if both or neither are configured.

**Optional fields** (`AGENT_NAME`, `AGENT_INSTRUCTIONS`, `AGENT_DEFAULT_PROMPT`, `DEVUI_PORT`, `DEVUI_AUTO_OPEN`) have defaults in `AppConfig.from_env()` and `.env.example`.

## Key Conventions

1. **Async-first**: `run_once()` is async; CLI wraps it with `asyncio.run()`. DevUI handles async internally.
2. **Frozen dataclass**: `AppConfig` is immutable (`frozen=True`) to prevent accidental mutation.
3. **Conditional imports**: Model clients are imported inside `_build_chat_client()` to avoid hard dependencies on unavailable providers.
4. **Dual naming for Azure fields**: Both `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` and `AZURE_OPENAI_DEPLOYMENT_NAME` map to the same config field for backward compatibility.

## Dependencies & Versions

- **agent-framework-azure-ai**: Provides `AzureOpenAIChatClient` and `ChatAgent` classes.
- **agent-framework-devui**: Provides `serve()` function for DevUI launch; requires `--pre` flag during install.
- **python-dotenv**: Loaded in `app/config.py` with silent fallback if missing.

Install with: `pip install --pre -r requirements.txt`

## Adding New Features

- **New agents**: Place in `agents/<agent_name>/agent.py`, import and instantiate from your own copy of `app/agent.py` or share the factory.
- **CLI commands**: Extend `app/cli.py` with additional async functions; keep `main()` as the entry point.
- **Custom config**: Add fields to `AppConfig` dataclass; update `.env.example` and validation logic in `validate()`.
- **Tests**: Follow `tests/test_config.py` pattern: save/restore `os.environ` in setUp/tearDown to avoid test pollution.

## Code Quality Expectations

When working on this Agent Framework project, apply the comprehensive Python coding guidelines from `.github/instructions/python.instructions.md`:

### Standards & Tools
- **Type hints**: All functions must have complete type annotations; use `mypy --strict src/`
- **Code format**: Format all code with `black`; verify with `isort`
- **Linting**: Run `pylint` and `ruff` for style and quality issues
- **Dead code**: Use `vulture` to detect and remove unused code (min-confidence 80%)
- **Testing**: Maintain 80%+ coverage with `pytest --cov=src tests/`
- **Security**: Run `bandit -r src/` for security vulnerabilities

### Architecture
- **Modularity**: No file exceeds ~300 lines; break code into focused, single-responsibility modules
- **SOLID Principles**: Apply dependency injection, interface segregation, and liskov substitution
- **Async-first**: Use async/await patterns for all I/O operations; never block
- **Error handling**: Define custom exceptions; use structured logging (no `print()` statements)

### Code Review Checklist
- ✓ All functions have type hints and docstrings (Google style)
- ✓ No cyclomatic complexity > 10; functions < 30 lines
- ✓ No global state or singletons; pass dependencies explicitly
- ✓ All public APIs documented; module-level docstrings present
- ✓ `black`, `isort`, `mypy --strict`, `pylint`, `vulture` pass
- ✓ Tests pass; coverage reports reviewed
- ✓ No hardcoded secrets, credentials, or configuration values
