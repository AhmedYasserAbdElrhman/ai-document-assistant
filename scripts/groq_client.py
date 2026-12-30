import os
from typing import Literal
from dotenv import load_dotenv
from groq import Groq
from groq.types.chat import ChatCompletion
load_dotenv()
api_key = os.environ.get("GROQ_API_KEY")

def send_messages(
    messages: list[dict],
    output_token_limit: int,
    *,
    model: str = "openai/gpt-oss-120b",
    response_format: dict | None = None,
    temperature: float | None = None,
    seed: int | None = None,
    reasoning_effort: Literal["low", "medium", "high"] | None = None,
) -> ChatCompletion:
    client = Groq(api_key=api_key)

    return client.chat.completions.create(
        messages=messages,
        model=model,
        max_completion_tokens=output_token_limit,
        response_format=response_format,
        temperature=temperature,
        seed=seed,
        reasoning_effort=reasoning_effort,
    )