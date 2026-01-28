# Agent Framework DevUI Quickstart

This project turns the original sample into a runnable Agent Framework app
that launches the **DevUI** for interactive testing.

## What’s included

- A reusable agent builder in `app/`
- A DevUI entrypoint in `app/devui_server.py`
- A DevUI-discoverable agent in `agents/quickstart_agent/`
- A tiny CLI runner in `app/cli.py`
- Configuration in `.env.example`

## Documentation

See [docs/README.md](docs/README.md) for architecture diagrams, state flows, and project reference material.

## Prerequisites

- Python 3.10+
- An Azure OpenAI deployment **or** OpenAI API key

## Setup

1) Create a virtual environment (recommended).

2) Install dependencies **(preview packages require `--pre`)**:

```bash
pip install --pre -r requirements.txt
```

1) Copy `.env.example` to `.env` and fill in **one** provider block.
   - `.env` is loaded automatically when running the Python entrypoints.
   - For DevUI CLI discovery (`devui ./agents`), you can also place a `.env`
     file under `agents/` or `agents/quickstart_agent/`.

## Run the DevUI

### Option A: DevUI CLI (directory discovery)

```bash
devui ./agents --port 8080
```

If the agent imports sibling modules, set `PYTHONPATH` to the project root.

### Option B: In-memory registration (Python entrypoint)

```bash
python -m app.devui_server
```

## Run the CLI

```bash
python -m app.cli
```

## Notes

- DevUI is a **sample UI** intended for local development.
- For production, build a custom interface and add auth.
