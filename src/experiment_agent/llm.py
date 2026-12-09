import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


def create_client() -> OpenAI:
    return OpenAI(
        api_key=os.environ["DEEPSEEK_API_KEY"],
        base_url=os.getenv(
            "DEEPSEEK_BASE_URL",
            "https://api.deepseek.com",
        ),
        timeout=60.0,
        max_retries=2,
    )


def main() -> None:
    client = create_client()

    response = client.chat.completions.create(
        model=os.getenv("DEEPSEEK_MODEL", "deepseek-flash"),
        messages=[
            {
                "role": "user",
                "content": "Write a Python function to compute gcd.",
            }
        ],
        max_tokens=1024,
        extra_body={
            "thinking": {"type": "disabled"},
        },
    )

    print(response.choices[0].message.content)
    print("\nUsage:", response.usage)


if __name__ == "__main__":
    main()
