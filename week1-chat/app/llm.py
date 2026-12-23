from collections.abc import Mapping, Sequence
from functools import cache

from openai import AsyncOpenAI

from copilot import CopilotClient

@cache
def _openai_client() -> tuple[AsyncOpenAI, str]:
    from app.config import settings

    return (
        AsyncOpenAI(api_key=settings.openai_api_key, base_url=settings.openai_base_url),
        settings.model_name,
    )


async def copilot_chat(messages: Sequence[Mapping[str, object]]) -> str:
    if len(messages) != 1 or messages[0].get("role") != "user":
        raise ValueError("The Copilot demo requires exactly one user message.")

    prompt = messages[0].get("content")
    if not isinstance(prompt, str) or not prompt.strip():
        raise ValueError("The Copilot demo requires a non-empty text message.")
    

    async with CopilotClient(mode="coding-agent") as client:
        async with await client.create_session(tools={"available_tools": []}) as session:
            reply = await session.send_and_wait(prompt)
            if reply is None:
                raise RuntimeError("Copilot returned no assistant message.")
            return reply.data.content


async def chat(messages: list[dict]):
    client, model_name = _openai_client()
    response = await client.chat.completions.create(
        model=model_name,
        messages=messages
    )
    return response.choices[0].message.content, response.usage

async def chat_stream(messages: list[dict]):
    client, model_name = _openai_client()
    completion  = await client.chat.completions.create(
        model=model_name,
        messages=messages,
        stream=True
    )
    async for chunk in completion:
        if not chunk.choices or not chunk.choices[0].delta:
            continue
        delta = chunk.choices[0].delta.content
        if delta:
            yield delta