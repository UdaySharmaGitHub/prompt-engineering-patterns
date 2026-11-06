from utils.llm import chat, DEFAULT_MODEL


def test_chat_returns_string(mock_openai, sample_messages):
    result = chat(sample_messages)
    assert isinstance(result, str)
    assert result == "Mock response"


def test_chat_default_model(mock_openai, sample_messages):
    chat(sample_messages)
    kwargs = mock_openai.chat.completions.create.call_args.kwargs
    assert kwargs["model"] == DEFAULT_MODEL


def test_chat_custom_model(mock_openai, sample_messages):
    chat(sample_messages, model="claude-opus-5-5")
    kwargs = mock_openai.chat.completions.create.call_args.kwargs
    assert kwargs["model"] == "claude-opus-5-5"


def test_chat_prepends_system_message(mock_openai, sample_messages):
    chat(sample_messages, system="You are a helpful assistant.")
    kwargs = mock_openai.chat.completions.create.call_args.kwargs
    assert kwargs["messages"][0] == {
        "role": "system",
        "content": "You are a helpful assistant.",
    }


def test_chat_no_system_by_default(mock_openai, sample_messages):
    chat(sample_messages)
    kwargs = mock_openai.chat.completions.create.call_args.kwargs
    assert kwargs["messages"][0]["role"] == "user"
