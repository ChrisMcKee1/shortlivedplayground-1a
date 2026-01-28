from __future__ import annotations

from typing import Any

from .config import AppConfig


def _build_chat_client(config: AppConfig) -> Any:
    if config.azure_openai_endpoint and config.azure_openai_deployment:
        from agent_framework.azure import AzureOpenAIChatClient

        return AzureOpenAIChatClient(
            endpoint=config.azure_openai_endpoint,
            deployment_name=config.azure_openai_deployment,
            api_key=config.azure_openai_api_key,
        )

    if config.openai_api_key and config.openai_model:
        from agent_framework.openai import OpenAIChatClient

        return OpenAIChatClient(
            api_key=config.openai_api_key,
            model_id=config.openai_model,
        )

    raise RuntimeError("No valid model configuration found.")


def build_agent(config: AppConfig | None = None):
    config = config or AppConfig.from_env()
    config.validate()

    from agent_framework import ChatAgent

    return ChatAgent(
        name=config.agent_name,
        instructions=config.instructions,
        chat_client=_build_chat_client(config),
    )


async def run_once(prompt: str, config: AppConfig | None = None) -> str:
    agent = build_agent(config)
    return await agent.run(prompt)
