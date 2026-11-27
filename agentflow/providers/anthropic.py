
import os
from typing import Any, Callable


def create_claude_agent(
    model: str,
    system_prompt: str = "",
    max_tokens: int = 1024,
) -> Callable[[dict], str]:

    try:
        from anthropic import Anthropic
    except ImportError as exc:
        raise ImportError(
            "Install the Anthropic SDK using: pip install anthropic"
        ) from exc

    api_key = os.getenv("ANTHROPIC_API_KEY")

    if not api_key:
        raise ValueError(
            "ANTHROPIC_API_KEY environment variable is required"
        )

    client = Anthropic(api_key=api_key)

    def run(context: dict[str, Any]) -> str:
        response = client.messages.create(
            model=model,
            max_tokens=max_tokens,
            system=system_prompt,
            messages=[
                {
                    "role": "user",
                    "content": str(context),
                }
            ],
        )

        return "\n".join(
            block.text
            for block in response.content
            if block.type == "text"
        )

    return run
