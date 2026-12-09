from experiment_agent.llm import create_client


def test_create_client(monkeypatch):
    monkeypatch.setenv("DEEPSEEK_API_KEY", "dummy-key")
    monkeypatch.setenv(
        "DEEPSEEK_BASE_URL",
        "https://api.deepseek.com",
    )

    with create_client() as client:
        assert client.api_key == "dummy-key"
        assert str(client.base_url).rstrip("/") == ("https://api.deepseek.com")
