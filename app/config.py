from __future__ import annotations

from dataclasses import dataclass
import os

try:
    from dotenv import load_dotenv

    load_dotenv()
except Exception:
    pass


@dataclass(frozen=True)
class AppConfig:
    agent_name: str
    instructions: str
    default_prompt: str
    azure_openai_endpoint: str | None
    azure_openai_deployment: str | None
    azure_openai_api_key: str | None
    openai_api_key: str | None
    openai_model: str | None

    @classmethod
    def from_env(cls) -> "AppConfig":
        return cls(
            agent_name=os.getenv("AGENT_NAME", "HelperAgent"),
            instructions=os.getenv(
                "AGENT_INSTRUCTIONS", "You are a concise and helpful assistant."
            ),
            default_prompt=os.getenv(
                "AGENT_DEFAULT_PROMPT", "Say hello in one short sentence."
            ),
            azure_openai_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
            azure_openai_deployment=(
                os.getenv("AZURE_OPENAI_CHAT_DEPLOYMENT_NAME")
                or os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")
            ),
            azure_openai_api_key=os.getenv("AZURE_OPENAI_API_KEY"),
            openai_api_key=os.getenv("OPENAI_API_KEY"),
            openai_model=(
                os.getenv("OPENAI_CHAT_MODEL_ID")
                or os.getenv("OPENAI_MODEL")
            ),
        )

    def validate(self) -> None:
        if self.azure_openai_endpoint and self.azure_openai_deployment:
            if not self.azure_openai_api_key:
                raise RuntimeError(
                    "Missing AZURE_OPENAI_API_KEY for Azure OpenAI authentication."
                )
            return

        if self.openai_api_key and self.openai_model:
            return

        raise RuntimeError(
            "Missing model configuration. Set AZURE_OPENAI_ENDPOINT + "
            "AZURE_OPENAI_CHAT_DEPLOYMENT_NAME + AZURE_OPENAI_API_KEY, "
            "or OPENAI_API_KEY + OPENAI_CHAT_MODEL_ID."
        )
