import asyncio

from app.llm import copilot_chat


async def main():
    # content, usage = await chat([{"role": "user", "content": "我是ycq"}])
    # print(content)
    # print(usage)
    messages = [
        {
            "role": "user",
            "content": "我是ycq",
        }
    ]
    print(await copilot_chat(messages))


if __name__ == "__main__":
    asyncio.run(main())