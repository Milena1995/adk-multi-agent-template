"""
Tests for the multi-agent template.

The structure tests run offline. The end-to-end test calls Gemini and only
runs when GOOGLE_API_KEY is set (in the environment or in main_agent/.env).
"""
import os
from pathlib import Path

import pytest
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[1] / "main_agent" / ".env")

from main_agent import root_agent, sequential_agent  # noqa: E402
from main_agent.tools import clean_text, detect_language  # noqa: E402


def test_agent_hierarchy():
    assert root_agent.name == "main_agent"
    assert [a.name for a in sequential_agent.sub_agents] == [
        "language_detector",
        "translator",
        "result_formatter",
    ]


def test_sub_agents_store_their_output_in_state():
    keys = [a.output_key for a in sequential_agent.sub_agents]
    assert keys == ["detected_language", "translated_text", "final_result"]


def test_detect_language():
    assert detect_language("this is a test")["language"] == "english"


def test_clean_text():
    result = clean_text("  hello    world  ")
    assert result["cleaned_text"] == "hello world"


@pytest.mark.skipif(not os.getenv("GOOGLE_API_KEY"), reason="GOOGLE_API_KEY not set")
async def test_end_to_end_translation():
    from main_agent.agent import run_once

    answer = await run_once("Translate 'Good morning' to French.")
    assert answer and "bonjour" in answer.lower()
