import json
import math

from pydantic import BaseModel, ConfigDict


class GCDArgs(BaseModel):
    model_config = ConfigDict(
        strict=True,
        extra="forbid",
    )

    a: int
    b: int


def gcd(a: int, b: int) -> int:
    return math.gcd(a, b)


TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "gcd",
            "description": ("Compute the greatest common divisor of two integers."),
            "parameters": GCDArgs.model_json_schema(),
        },
    }
]


def execute_tool(name: str, arguments: str) -> str:
    if name == "gcd":
        args = GCDArgs.model_validate_json(arguments)
        result = gcd(args.a, args.b)
        return json.dumps({"result": result})

    raise ValueError(f"Unknown tool: {name}")
