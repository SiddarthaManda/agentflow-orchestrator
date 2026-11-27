
import os
import sys
import unittest
from unittest.mock import Mock, patch

from agentflow.providers.anthropic import create_claude_agent


class TestAnthropicProvider(unittest.TestCase):

    def test_missing_api_key(self):
        mock_sdk = Mock()

        with patch.dict(sys.modules, {"anthropic": mock_sdk}):
            with patch.dict(os.environ, {}, clear=True):
                with self.assertRaises(ValueError):
                    create_claude_agent(model="test-model")

    def test_missing_sdk(self):
        with patch.dict(sys.modules, {"anthropic": None}):
            with self.assertRaises(ImportError):
                create_claude_agent(model="test-model")

    def test_successful_response(self):
        mock_sdk = Mock()
        mock_client = mock_sdk.Anthropic.return_value

        mock_client.messages.create.return_value.content = [
            Mock(type="text", text="Test response")
        ]

        with patch.dict(sys.modules, {"anthropic": mock_sdk}):
            with patch.dict(
                os.environ,
                {"ANTHROPIC_API_KEY": "test-key"}
            ):
                agent = create_claude_agent(
                    model="test-model",
                    system_prompt="Test instructions"
                )

                result = agent({"task": "Test workflow"})

        self.assertEqual(result, "Test response")

        mock_client.messages.create.assert_called_once_with(
            model="test-model",
            max_tokens=1024,
            system="Test instructions",
            messages=[
                {
                    "role": "user",
                    "content": "{'task': 'Test workflow'}"
                }
            ]
        )


if __name__ == "__main__":
    unittest.main()
