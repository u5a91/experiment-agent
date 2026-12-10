import json

import pytest

from experiment_agent import tool_calling
from experiment_agent.llm import create_client


@pytest.mark.integration
def test_tool_calling(monkeypatch):
    calls = []
    original_execute_tool = tool_calling.execute_tool

    def tracked_execute_tool(name: str, arguments: str) -> str:
        calls.append((name, json.loads(arguments)))
        return original_execute_tool(name, arguments)

    monkeypatch.setattr(
        tool_calling,
        "execute_tool",
        tracked_execute_tool,
    )

    with create_client() as client:
        result = tool_calling.run_tool_calling(
            client,
            "You must use the gcd tool to compute the GCD of 12345678 and 87654321. "
            "Return only the resulting integer.",
        )

    assert len(calls) == 1

    name, arguments = calls[0]

    assert name == "gcd"
    assert sorted(arguments.values()) == [
        12345678,
        87654321,
    ]
    assert result.strip() == "9"
