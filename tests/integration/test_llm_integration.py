import os

import pytest

from experiment_agent.llm import create_client


@pytest.mark.integration
def test_deepseek_completion():
    if not os.getenv("DEEPSEEK_API_KEY"):
        pytest.skip("DEEPSEEK_API_KEY is not set")

    with create_client() as client:
        response = client.chat.completions.create(
            model=os.getenv(
                "DEEPSEEK_MODEL",
                "deepseek-flash",
            ),
            messages=[
                {
                    "role": "user",
                    "content": "Reply with OK only.",
                }
            ],
            max_tokens=32,
            extra_body={
                "thinking": {"type": "disabled"},
            },
        )

    assert response.choices[0].message.content
    assert response.usage is not None
    assert response.usage.total_tokens > 0
