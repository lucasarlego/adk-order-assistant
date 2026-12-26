"""Order assistant: chat in the terminal."""

import asyncio

from agent import build_agent


async def main() -> None:
    from google.adk.runners import InMemoryRunner

    runner = InMemoryRunner(agent=build_agent(), app_name="agent")
    while message := input("\nyou > ").strip():  # an empty line exits
        await runner.run_debug(message)


if __name__ == "__main__":
    asyncio.run(main())
