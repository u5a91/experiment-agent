import json

import pytest
from pydantic import ValidationError

from experiment_agent.tools import execute_tool, gcd


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        (48, 18, 6),
        (17, 13, 1),
        (0, 5, 5),
        (0, 0, 0),
        (-48, 18, 6),
    ],
)
def test_gcd(a, b, expected):
    assert gcd(a, b) == expected


def test_execute_tool():
    result = execute_tool(
        "gcd",
        '{"a": 48, "b": 18}',
    )
    assert json.loads(result) == {"result": 6}


def test_unknown_tool():
    with pytest.raises(ValueError, match="Unknown tool"):
        execute_tool("unknown", "{}")


@pytest.mark.parametrize(
    "arguments",
    [
        '{"a": 48}',
        '{"a": "48", "b": 18}',
        '{"a": 48, "b": 18, "c": 1}',
        "invalid json",
    ],
)
def test_invalid_arguments(arguments):
    with pytest.raises(ValidationError):
        execute_tool("gcd", arguments)
