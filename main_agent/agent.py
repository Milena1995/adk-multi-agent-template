"""
Main Agent - Translation Coordinator
====================================
"""
import asyncio
import os
import uuid

from google.adk.agents import LlmAgent
from google.adk.runners import InMemoryRunner
from google.genai import types

from .config import MODEL
from .prompt import get_instruction
from .tools import get_main_agent_tools

root_agent = LlmAgent(
    name="main_agent",
    model=MODEL,
    description="Translation coordinator agent that manages translation requests and delegates to processing agents with language detection and translation tools",
    instruction=get_instruction(),
    tools=get_main_agent_tools(),
)


async def run_once(message: str) -> str | None:
    """Send one message to the agent and return its final text answer."""
    runner = InMemoryRunner(agent=root_agent, app_name="translation_agent")

    # The session must be created under the runner's app_name, otherwise
    # runner.run_async() cannot find it.
    session = await runner.session_service.create_session(
        app_name=runner.app_name,
        user_id="test_user",
        session_id=str(uuid.uuid4()),
    )

    final_text = None
    async for event in runner.run_async(
        user_id=session.user_id,
        session_id=session.id,
        new_message=types.Content(role="user", parts=[types.Part(text=message)]),
    ):
        for call in event.get_function_calls():
            print(f"🔧 {event.author} is calling: {call.name}")
        if event.is_final_response() and event.content and event.content.parts:
            final_text = event.content.parts[0].text
            print(f"✅ Final response from {event.author}: {final_text}")

    await runner.close()
    return final_text


async def main():
    print(f"🔑 API key present: {bool(os.getenv('GOOGLE_API_KEY'))} | model: {MODEL}")
    await run_once("Can you translate 'Hello, how are you today?' to French?")


if __name__ == "__main__":
    asyncio.run(main())
