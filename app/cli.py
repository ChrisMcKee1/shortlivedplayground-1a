from __future__ import annotations

import asyncio

from .agent import run_once
from .config import AppConfig


async def main() -> None:
    config = AppConfig.from_env()
    response = await run_once(config.default_prompt, config)
    print(response)


if __name__ == "__main__":
    asyncio.run(main())
