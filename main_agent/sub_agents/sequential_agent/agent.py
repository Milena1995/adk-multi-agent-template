"""
Sequential Agent - Translation Processor
========================================
"""

from google.adk.agents import LlmAgent, SequentialAgent

from ...config import MODEL
from .prompt import (
    get_language_detection_prompt,
    get_translation_prompt,
    get_result_formatting_prompt
)

# Step 1: Language Detection
step1_detect = LlmAgent(
    name="language_detector",
    model=MODEL,
    instruction=get_language_detection_prompt(),
    output_key="detected_language"
)

# Step 2: Translation
step2_translate = LlmAgent(
    name="translator",
    model=MODEL,
    instruction=get_translation_prompt(),
    output_key="translated_text"
)

# Step 3: Result Formatting
step3_format = LlmAgent(
    name="result_formatter",
    model=MODEL,
    instruction=get_result_formatting_prompt(),
    output_key="final_result"
)

sequential_agent = SequentialAgent(
        name="sequential_agent",
        description="Sequential translation agent that processes translation requests in 3 steps: language detection, translation, and result formatting",
        sub_agents=[step1_detect, step2_translate, step3_format]
    )

