"""
Sequential Translation Agent Prompt Instructions
===============================================

Simple translation processing agent.
"""

def get_language_detection_prompt() -> str:
    """Get the language detection step prompt."""
    return "Detect the source language from the input text. Return the detected language."


def get_translation_prompt() -> str:
    """Get the translation step prompt."""
    return "Translate the text from {detected_language} to the target language. Use the original text and detected language."


def get_result_formatting_prompt() -> str:
    """Get the result formatting step prompt."""
    return "Format the final translation result with metadata including original text, translated text, source language, and target language."

# Export all prompt functions
__all__ = [
    "get_language_detection_prompt",
    "get_translation_prompt",
    "get_result_formatting_prompt"
]
