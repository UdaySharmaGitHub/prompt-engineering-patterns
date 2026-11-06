import pytest
from unittest.mock import MagicMock, patch


@pytest.fixture
def mock_openai():
    """Patch the OpenAI client so no real API calls are made."""
    with patch("utils.llm.OpenAI") as MockClass:
        instance = MockClass.return_value
        message = MagicMock()
        message.content = "Mock response"
        choice = MagicMock()
        choice.message = message
        instance.chat.completions.create.return_value.choices = [choice]
        yield instance


@pytest.fixture
def sample_messages():
    return [{"role": "user", "content": "Hello"}]
