import os

from openai import OpenAI

from experiment_agent.llm import create_client
from experiment_agent.tools import TOOLS, execute_tool


def run_tool_calling(
    client: OpenAI,
    prompt: str,
) -> str:
    model = os.getenv("DEEPSEEK_MODEL", "deepseek-flash")
    messages = [{"role": "user", "content": prompt}]

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        tools=TOOLS,
        tool_choice="auto",
        max_tokens=1024,
        extra_body={
            "thinking": {"type": "disabled"},
        },
    )

    message = response.choices[0].message

    if not message.tool_calls:
        return message.content or ""

    messages.append(message.model_dump(exclude_none=True))

    for tool_call in message.tool_calls:
        result = execute_tool(
            tool_call.function.name,
            tool_call.function.arguments,
        )

        messages.append(
            {
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": result,
            }
        )

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        tools=TOOLS,
        tool_choice="none",
        max_tokens=1024,
        extra_body={
            "thinking": {"type": "disabled"},
        },
    )

    return response.choices[0].message.content or ""


def main() -> None:
    with create_client() as client:
        result = run_tool_calling(
            client,
            "Use the gcd tool to compute the GCD of 12345678 and 87654321.",
        )
        print(result)


if __name__ == "__main__":
    main()
