import os
import unittest

from app.config import AppConfig


class TestAppConfig(unittest.TestCase):
    def setUp(self) -> None:
        self._original_env = dict(os.environ)

    def tearDown(self) -> None:
        os.environ.clear()
        os.environ.update(self._original_env)

    def test_validate_azure_openai(self) -> None:
        os.environ.update(
            {
                "AZURE_OPENAI_ENDPOINT": "https://example.openai.azure.com/",
                "AZURE_OPENAI_CHAT_DEPLOYMENT_NAME": "gpt-4o-mini",
                "AZURE_OPENAI_API_KEY": "test-key",
            }
        )
        config = AppConfig.from_env()
        config.validate()

    def test_validate_openai(self) -> None:
        os.environ.update(
            {
                "OPENAI_API_KEY": "test-key",
                "OPENAI_CHAT_MODEL_ID": "gpt-4o-mini",
            }
        )
        config = AppConfig.from_env()
        config.validate()

    def test_validate_missing(self) -> None:
        config = AppConfig.from_env()
        with self.assertRaises(RuntimeError):
            config.validate()


if __name__ == "__main__":
    unittest.main()
