from __future__ import annotations

import os

from agent_framework.devui import serve

from .agent import build_agent
from .config import AppConfig


def main() -> None:
    config = AppConfig.from_env()
    agent = build_agent(config)

    auto_open = os.getenv("DEVUI_AUTO_OPEN", "true").lower() == "true"
    port = int(os.getenv("DEVUI_PORT", "8080"))

    serve(entities=[agent], auto_open=auto_open, port=port)


if __name__ == "__main__":
    main()
